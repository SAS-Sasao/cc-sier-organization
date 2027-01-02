#!/usr/bin/env python3
"""テナント分離のひな形の試験。守りが効くことと、守りを 1 つ外すと落ちることを、本物の PostgreSQL で見る。

  docker run -d --name gn-tenant-pg17 --memory 512m -e POSTGRES_HOST_AUTH_METHOD=trust postgres:17.12
  python3 run.py gn-tenant-pg17            # 全部の試験
  python3 run.py gn-tenant-pg17 --break    # 守りを 1 つずつ外して、落ちる試験を見る
  docker stop gn-tenant-pg17 && docker rm gn-tenant-pg17

Docker と Python 3 の標準の物だけで動く。番号は外へ開かない（docker exec で中から打つ）。
"""
import json
import pathlib
import subprocess
import sys
import time

D = pathlib.Path(__file__).resolve().parent
PG = sys.argv[1]
if not PG.startswith("gn-tenant-"):      # DB を消し、ロールを変えるので、試験用に起こした容器のほかでは動かさない
    raise SystemExit("容器の名前は gn-tenant- で始める（試験用の容器だけを使う）")
A, B = "aaaaaaaa-0000-4000-8000-000000000001", "bbbbbbbb-0000-4000-8000-000000000001"
A_ORD, B_ORD = "aaaaaaaa-0000-4000-8000-0000000000d1", "bbbbbbbb-0000-4000-8000-0000000000d1"
A_CUS, B_CUS = "aaaaaaaa-0000-4000-8000-0000000000c1", "bbbbbbbb-0000-4000-8000-0000000000c1"
NEW = "cccccccc-0000-4000-8000-000000000001"


def psql(db, sql, role="postgres"):
    """1 つの接続で sql を流し、出た行とエラーの番号（SQLSTATE）を順に返す。"""
    r = subprocess.run(["docker", "exec", "-i", PG, "psql", "-XqAt", "-U", role, "-d", db, "-f", "-"],
                       input="\\set VERBOSITY sqlstate\n" + sql, capture_output=True, text=True)
    out = [x for x in r.stdout.splitlines() if x]
    err = ["E" + x.rsplit(" ", 1)[1] for x in r.stderr.splitlines() if "ERROR:" in x]
    return out + err


def f(name):
    return (D / name).read_text(encoding="utf-8")


def build(db, extra=""):
    psql("postgres", f"DROP DATABASE IF EXISTS {db} WITH (FORCE)")
    psql("postgres", f"CREATE DATABASE {db}")
    got = psql(db, f"GRANT CREATE ON DATABASE {db} TO gn_owner;\n" + f("02_schema.sql") + f("03_policies.sql") + f("05_seed.sql") + extra)
    if got:
        raise SystemExit(f"組み立てで失敗: {got}")


OPT = {"set": "SET LOCAL", "job_tenant": A, "take": "04_take_job.sql"}      # 守りを外すときに差し替える、アプリの側の決まり


def tx(tenant, body, end="ROLLBACK"):
    head = f"{OPT['set']} app.tenant_id = '{tenant}';" if tenant else ""
    return f"BEGIN; {head} {body}; {end};\n"


READ = "SELECT order_no FROM sales.sales_order ORDER BY 1"
DEFINER = f"""CREATE FUNCTION sales.f_total() RETURNS numeric LANGUAGE sql SECURITY DEFINER AS 'SELECT sum(amount) FROM sales.sales_order';
ALTER FUNCTION sales.f_total() OWNER TO gn_owner; GRANT EXECUTE ON FUNCTION sales.f_total() TO gn_app;"""


TABLES = ("ref.tax_rate", "control.tenant", "sales.customer", "sales.sales_order", "sales.sales_order_history", "integration.outbox", "integration.job_lane", "integration.job")


def bare(db):
    """何の権限も渡していないロールを作り、全部の表を 1 つずつ空にしてみる。PUBLIC（全員）に渡した権限は、ここに出る。"""
    psql(db, "CREATE ROLE gn_probe; GRANT USAGE ON SCHEMA ref, control, sales, integration TO gn_probe")
    try:
        return psql(db, "SET ROLE gn_probe;" + "".join(f"BEGIN; TRUNCATE {t} CASCADE; ROLLBACK;" for t in TABLES))
    finally:
        psql(db, "DROP OWNED BY gn_probe; DROP ROLE gn_probe")


# 最初からある管理者（oid 10）のほかに、RLS を素通りできるロールと、表の所有者になれるログインのロールを並べる
STRONG = """SELECT r.rolname FROM pg_roles r WHERE r.oid <> 10 AND (r.rolsuper OR r.rolbypassrls OR (r.rolcanlogin AND EXISTS (
  SELECT 1 FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
  WHERE c.relkind = 'r' AND n.nspname IN ('ref', 'control', 'sales', 'integration') AND pg_has_role(r.oid, c.relowner, 'MEMBER')))) ORDER BY 1"""


def jobs(db):
    """A 社が 200 件積んだ直後に B 社が 1 件積む。働き手は 4 つ、1 件 20 ミリ秒。最初の 1 件が始まってから B 社の番が来るまでの時間と、A 社の同時の数を測る。"""
    psql(db, f"""UPDATE integration.job_lane SET running = 0; DELETE FROM integration.job;
      INSERT INTO integration.job (tenant_id, lane) SELECT '{A}', '集計' FROM generate_series(1, 200);
      INSERT INTO integration.job (tenant_id, lane) VALUES ('{B}', '集計');
      UPDATE integration.job SET created_at = clock_timestamp();""")
    take = f(OPT["take"]).rstrip().rstrip(";") + " \\gset\n"
    one = ("\\unset job_id\n" + take + "\\if :{?job_id}\nSELECT pg_sleep(0.02) \\g /dev/null\n"
           "BEGIN; UPDATE integration.job SET status = 'done', finished_at = clock_timestamp() WHERE tenant_id = :'tenant_id' AND job_id = :job_id;"
           " UPDATE integration.job_lane SET running = running - 1 WHERE tenant_id = :'tenant_id' AND lane = :'lane' AND running > 0; COMMIT;\n"
           "\\else\nSELECT count(*) = 0 AS fin FROM integration.job WHERE status = 'queued' \\gset\n\\if :fin\n\\q\n\\endif\nSELECT pg_sleep(0.02) \\g /dev/null\n\\endif\n")
    script = "\\set lane '集計'\n" + one * 600
    ps = [subprocess.Popen(["docker", "exec", "-i", PG, "psql", "-XqAt", "-U", "gn_dispatch", "-d", db, "-f", "-"], stdin=subprocess.PIPE,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, text=True) for _ in range(4)]
    for p in ps:
        p.stdin.write(script); p.stdin.close()
    for p in ps:
        p.wait()
    w = psql(db, f"""SELECT round(extract(epoch FROM started_at - (SELECT min(started_at) FROM integration.job)) * 1000) FROM integration.job WHERE tenant_id = '{B}';
      SELECT max(n) FROM (SELECT (SELECT count(*) FROM integration.job y WHERE y.tenant_id = x.tenant_id AND y.started_at <= x.started_at AND y.finished_at > x.started_at) n
                          FROM integration.job x WHERE x.tenant_id = '{A}') s;
      SELECT count(*) FROM integration.job WHERE status = 'done';""")
    return [int(float(v)) for v in w] if len(w) == 3 else w


# 番号, 条件, 期待する結果, 実際を返す関数, 合否（実際 → 真偽）
T = [
 ("T01", "A 社で、B 社の受注の ID を読む", "0 件。A 社の 1 件だけが見える", lambda d: psql(d, tx(A, f"SELECT count(*) FROM sales.sales_order WHERE order_id = '{B_ORD}'; {READ}"), "gn_app"), ["0", "SO-001"]),
 ("T02", "A 社で、B 社の ID の受注を書き換える", "0 件。B 社の金額は変わらない", lambda d: psql(d, tx(A, f"UPDATE sales.sales_order SET amount = 1 WHERE order_id = '{B_ORD}' RETURNING order_no", "COMMIT") + tx(B, "SELECT amount FROM sales.sales_order"), "gn_app"), ["9000.00"]),
 ("T03", "A 社で、B 社の ID の受注を消す", "0 件。B 社の受注は残る", lambda d: psql(d, tx(A, f"DELETE FROM sales.sales_order WHERE order_id = '{B_ORD}' RETURNING order_no") + tx(B, READ), "gn_app"), ["SO-900"]),
 ("T04", "A 社で、B 社の tenant_id を付けて足す", "エラー（42501）", lambda d: psql(d, tx(A, f"INSERT INTO sales.customer VALUES ('{B}', '{NEW}', 'C-X', 'x')"), "gn_app"), ["E42501"]),
 ("T05", "A 社の得意先の tenant_id を、B 社に書き換える（WHERE あり・なし）", "どちらもエラー（42501）", lambda d: psql(d, tx(A, f"UPDATE sales.customer SET tenant_id = '{B}' WHERE customer_id = '{A_CUS}'") + tx(A, f"DELETE FROM sales.sales_order; UPDATE sales.customer SET tenant_id = '{B}'"), "gn_app"), ["E42501", "E42501"]),
 ("T06", "テナント未設定（新しい接続）で、読む・足す", "読むと 0 件、足すとエラー（42501）", lambda d: psql(d, tx(None, "SELECT count(*) FROM sales.sales_order") + tx(None, f"INSERT INTO sales.customer (customer_id, customer_code, name) VALUES ('{NEW}', 'C-X', 'x')"), "gn_app"), ["0", "E42501"]),
 ("T07", "A 社で使った接続で、テナント未設定のまま読む", "0 件。エラーにならない", lambda d: psql(d, tx(A, READ, "COMMIT") + tx(None, "SELECT count(*) FROM sales.sales_order"), "gn_app"), ["SO-001", "0"]),
 ("T08", "同じ接続で、A 社の直後に B 社", "B 社の 1 件だけ", lambda d: psql(d, tx(A, READ, "COMMIT") + tx(B, READ, "COMMIT"), "gn_app"), ["SO-001", "SO-900"]),
 ("T09", "A 社で、ビューを読む", "A 社の 1 件だけ", lambda d: psql(d, tx(A, "SELECT order_no FROM sales.order_list ORDER BY 1"), "gn_app"), ["SO-001"]),
 ("T10", "A 社で受注を直し、履歴の表を読む", "A 社の 2 件だけ（元の 1 件と、今の 1 件）", lambda d: psql(d, tx(A, "UPDATE sales.sales_order SET amount = 1100; SELECT amount FROM sales.sales_order_history ORDER BY 1"), "gn_app"), ["900.00", "1000.00"]),
 ("T11", "A 社で、B 社が使っている得意先コードを足す", "足せる（B 社に在ることが分からない）", lambda d: psql(d, tx(A, f"INSERT INTO sales.customer (customer_id, customer_code, name) VALUES ('{NEW}', 'C-777', 'x') RETURNING customer_code"), "gn_app"), ["C-777"]),
 ("T12", "A 社の受注に、B 社の得意先の ID を付ける", "エラー（23503）。在りもしない ID と同じ返り方", lambda d: psql(d, "".join(tx(A, f"INSERT INTO sales.sales_order (order_id, order_no, customer_id, ordered_on, amount) VALUES ('{NEW}', 'SO-X', '{c}', '2027-01-04', 1)") for c in (B_CUS, NEW)), "gn_app"), ["E23503", "E23503"]),
 ("T13", "A 社で、B 社のジョブを積む", "エラー（42501）", lambda d: psql(d, tx(A, f"INSERT INTO integration.job (tenant_id, lane) VALUES ('{B}', '集計')"), "gn_app"), ["E42501"]),
 ("T14", "A 社のジョブの中身が、B 社の受注の ID を指す", "0 件（ジョブを失敗にする）", lambda d: psql(d, tx(OPT["job_tenant"], f"SELECT count(*) FROM sales.sales_order WHERE order_id = '{B_ORD}'"), "gn_app"), ["0"]),
 ("T15", "A 社で、B 社の名前のイベントを書く", "エラー（42501）", lambda d: psql(d, tx(A, f"INSERT INTO integration.outbox VALUES ('{B}', '{NEW}', 'order.confirmed', '{B_ORD}')"), "gn_app"), ["E42501"]),
 ("T16", "ジョブを選ぶロールで、業務の表とジョブの中身を読む", "どちらもエラー（42501）", lambda d: psql(d, f"{READ}; SELECT subject_id FROM integration.job;", "gn_dispatch"), ["E42501", "E42501"]),
 ("T17", "所有者の権限で動く関数を、A 社で呼ぶ", "A 社の合計だけ（1000）", lambda d: psql(d, DEFINER) + psql(d, tx(A, "SELECT sales.f_total()"), "gn_app") + psql(d, "DROP FUNCTION sales.f_total()"), ["1000.00"]),
 ("T18", "全社共通の表を、読む・書く", "読める（2 件）。書くとエラー（42501）", lambda d: psql(d, "SELECT count(*) FROM ref.tax_rate; UPDATE ref.tax_rate SET rate = 0;", "gn_app"), ["2", "E42501"]),
 ("T19", "A 社で、テナントの一覧を読む", "自社の 1 行だけ", lambda d: psql(d, tx(A, "SELECT name FROM control.tenant ORDER BY 1"), "gn_app"), ["A"]),
 ("T20", "A 社で、表を空にする（TRUNCATE）", "エラー（42501）", lambda d: psql(d, tx(A, "TRUNCATE sales.sales_order_history"), "gn_app"), ["E42501"]),
 ("T21", "上限（試験では 200 ミリ秒）を超える問い合わせ", "打ち切り（57014）", lambda d: psql(d, "SELECT pg_sleep(1) \\g /dev/null\n", "gn_app"), ["E57014"]),
 ("T22", "A 社が 200 件積んだ直後に、B 社が 1 件積む", "最初の 1 件が始まってから、200 ミリ秒以内に B 社の番が来る。A 社の同時は 1 件。201 件とも終わる", jobs, lambda g: len(g) == 3 and g[0] <= 200 and g[1] == 1 and g[2] == 201),
 ("T23", "CI の検査を、ひな形の DB に当てる", "0 行", lambda d: psql(d, f("06_ci_check.sql")), []),
 ("T32", "何の権限も渡していないロールで、全部の表を 1 つずつ空にする（TRUNCATE）", "どの表もエラー（42501）", bare, ["E42501"] * len(TABLES)),
 ("T33", "RLS を素通りできるロールと、表の所有者になれるログインのロールを、全部のロールから探す", "0 行（最初からある管理者を除く）", lambda d: psql(d, STRONG), []),
]
TIMEOUT = "ALTER ROLE gn_app IN DATABASE {db} SET statement_timeout = '200ms';"
ALL = "DO $$ DECLARE t text; BEGIN FOREACH t IN ARRAY ARRAY['sales.customer','sales.sales_order','sales.sales_order_history','integration.outbox','integration.job_lane','integration.job','control.tenant'] LOOP EXECUTE format('{}', t); END LOOP; END $$;"
POL = "ALTER POLICY tenant_isolation ON %s USING ({0}) WITH CHECK ({1});"
STD = "tenant_id = NULLIF(current_setting('app.tenant_id', true), '')::uuid"


def pol(u, c):
    return ALL.format(POL.format(u, c).replace("'", "''"))


# 番号, 外す守り, SQL, アプリの側の差し替え, 落ちるはずの試験
M = [
 ("M01", "受注の表の RLS を外す", "ALTER TABLE sales.sales_order DISABLE ROW LEVEL SECURITY;", {}, {"T01", "T02", "T03", "T06", "T07", "T08", "T14", "T23"}),
 ("M02", "FORCE を外す", ALL.format("ALTER TABLE %s NO FORCE ROW LEVEL SECURITY"), {}, {"T17", "T23"}),
 ("M03", "FORCE を外し、アプリを所有者にする", ALL.format("ALTER TABLE %s NO FORCE ROW LEVEL SECURITY") + "ALTER TABLE sales.sales_order OWNER TO gn_app;", {}, {"T01", "T02", "T03", "T23"}),
 ("M04", "アプリのロールに BYPASSRLS を付ける", "ALTER ROLE gn_app BYPASSRLS;", {}, {"T01", "T04", "T08", "T23"}),
 ("M05", "WITH CHECK を「いつも真」にする", pol(STD, "true"), {}, {"T04", "T05", "T13", "T15", "T23"}),
 ("M06", "ポリシーの current_setting から true を外す", pol("tenant_id = current_setting('app.tenant_id')::uuid", "tenant_id = current_setting('app.tenant_id')::uuid"), {}, {"T06", "T07", "T23"}),
 ("M07", "ポリシーの NULLIF を外す", pol("tenant_id = current_setting('app.tenant_id', true)::uuid", "tenant_id = current_setting('app.tenant_id', true)::uuid"), {}, {"T07", "T23"}),
 ("M08", "SET LOCAL の代わりに SET を使う", "", {"set": "SET"}, {"T07"}),
 ("M09", "ビューを管理者（スーパーユーザー）が作り、security_invoker を付けない", "DROP VIEW sales.order_list; CREATE VIEW sales.order_list AS SELECT order_no FROM sales.sales_order; GRANT SELECT ON sales.order_list TO gn_app;", {}, {"T09", "T23"}),
 ("M10", "履歴の表の RLS を外す", "ALTER TABLE sales.sales_order_history DISABLE ROW LEVEL SECURITY;", {}, {"T10", "T23"}),
 ("M11", "一意制約から tenant_id を外す", "ALTER TABLE sales.customer DROP CONSTRAINT customer_tenant_id_customer_code_key, ADD UNIQUE (customer_code);", {}, {"T11", "T23"}),
 ("M12", "外部キーから tenant_id を外す", "ALTER TABLE sales.customer ADD CONSTRAINT x UNIQUE (customer_id); ALTER TABLE sales.sales_order DROP CONSTRAINT sales_order_tenant_id_customer_id_fkey, ADD FOREIGN KEY (customer_id) REFERENCES sales.customer (customer_id);", {}, {"T12", "T23"}),
 ("M13", "ジョブと送信待ちイベントの RLS を外す", "ALTER TABLE integration.job DISABLE ROW LEVEL SECURITY; ALTER TABLE integration.outbox DISABLE ROW LEVEL SECURITY;", {}, {"T13", "T15", "T23"}),
 ("M14", "ジョブのテナントを、行でなく中身から決める", "", {"job_tenant": B}, {"T14"}),
 ("M15", "ジョブを選ぶロールに、業務の表とジョブの全部の列を読ませる", "GRANT USAGE ON SCHEMA sales TO gn_dispatch; GRANT SELECT ON sales.sales_order, integration.job TO gn_dispatch;", {}, {"T16", "T23"}),
 ("M16", "全社共通の表の書き込みを、アプリに渡す", "GRANT UPDATE ON ref.tax_rate TO gn_app;", {}, {"T18", "T23"}),
 ("M17", "テナントの一覧の RLS を外す", "ALTER TABLE control.tenant DISABLE ROW LEVEL SECURITY;", {}, {"T19", "T23"}),
 ("M18", "TRUNCATE の権限をアプリに渡す", "GRANT TRUNCATE ON ALL TABLES IN SCHEMA sales TO gn_app;", {}, {"T20", "T23"}),
 ("M19", "問い合わせの時間の上限を外す", "NOTIMEOUT", {}, {"T21"}),
 ("M20", "ジョブを、積んだ順に取る", "", {"take": "04b_take_fifo.sql"}, {"T22"}),
 ("M21", "RLS の無いテナントの表を 1 つ足す", "CREATE TABLE sales.forgotten (tenant_id uuid NOT NULL, id uuid NOT NULL, PRIMARY KEY (tenant_id, id)); ALTER TABLE sales.forgotten OWNER TO gn_owner;", {}, {"T23"}),
 ("M22", "ビューの security_invoker だけを外す（作る人は表の所有者、FORCE は付いたまま）", "ALTER VIEW sales.order_list SET (security_invoker = false);", {}, {"T23"}),
 ("M23", "ビューの security_invoker と、FORCE を外す", ALL.format("ALTER TABLE %s NO FORCE ROW LEVEL SECURITY") + "ALTER VIEW sales.order_list SET (security_invoker = false);", {}, {"T09", "T17", "T23"}),
 ("M24", "tenant_id の無い表を 1 つ足す", "CREATE TABLE sales.forgotten2 (id uuid PRIMARY KEY); ALTER TABLE sales.forgotten2 OWNER TO gn_owner;", {}, {"T23"}),
 ("M25", "アプリに、所有者のロールを渡す", "GRANT gn_owner TO gn_app;", {}, {"T18", "T20", "T23", "T33"}),
 ("M26", "TRUNCATE の権限を、全員（PUBLIC）に渡す", "GRANT TRUNCATE ON integration.job TO PUBLIC;", {}, {"T23", "T32"}),
 ("M27", "別の名前のロールに BYPASSRLS を付ける", "CREATE ROLE report_reader LOGIN BYPASSRLS;", {}, {"T23", "T33"}),
 ("M28", "アプリのロールの既定に、A 社のテナントを入れる", f"ALTER ROLE gn_app IN DATABASE {{db}} SET app.tenant_id = '{A}';", {}, {"T06", "T07", "T23"}),
 ("M29", "全社共通の表の書き込みを、全員（PUBLIC）に渡す", "GRANT UPDATE ON ref.tax_rate TO PUBLIC;", {}, {"T18", "T23"}),
]


def run(db, only=None):
    res = []
    for no, cond, want, fn, ok in T:
        got = fn(db)
        good = ok(got) if callable(ok) else got == ok
        res.append({"no": no, "cond": cond, "want": want, "got": got, "ok": good})
    return res


def main():
    ver = psql("postgres", "SHOW server_version")[0]
    print("PostgreSQL", ver)
    if not psql("postgres", "SELECT 1 FROM pg_roles WHERE rolname = 'gn_app'"):
        psql("postgres", f("01_roles.sql"))
    db = "t_base"
    build(db, TIMEOUT.format(db=db))
    res = run(db)
    for r in res:
        print("合格" if r["ok"] else "不合格", r["no"], r["cond"], "→", r["got"])
    out = {"version": ver, "base": res, "break": []}
    if "--break" in sys.argv:
        for no, what, sql, opt, want in M:
            db = "t_" + no.lower()
            build(db, ("" if sql == "NOTIMEOUT" else TIMEOUT.format(db=db)) + (sql.replace("{db}", db) if sql != "NOTIMEOUT" else ""))
            keep = dict(OPT); OPT.update(opt)
            try:
                bad = {r["no"]: r["got"] for r in run(db) if not r["ok"]}
            finally:
                OPT.clear(); OPT.update(keep)
                psql("postgres", "ALTER ROLE gn_app NOBYPASSRLS; REVOKE gn_owner FROM gn_app; DROP ROLE IF EXISTS report_reader")
            hit = want <= set(bad)
            out["break"].append({"no": no, "what": what, "want": sorted(want), "failed": bad, "ok": hit})
            print("落ちた" if hit else "★落ちるはずの試験が通った", no, what, "→", json.dumps(bad, ensure_ascii=False)[:600])
            psql("postgres", f"DROP DATABASE {db} WITH (FORCE)")
    (D / f"result-{ver.split(' ')[0]}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0 if all(r["ok"] for r in res) and all(b["ok"] for b in out["break"]) else 1


if __name__ == "__main__":
    sys.exit(main())
