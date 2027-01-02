#!/usr/bin/env python3
"""ひな形の外で確かめた事。使い方: python3 extra.py gn-tenant-pg17"""
import subprocess, sys
sys.argv = [sys.argv[0], sys.argv[1]]
import run as R
d = "t_extra"
R.build(d, "ALTER ROLE gn_owner LOGIN;")
def sh(cmd): 
    r = subprocess.run(["docker", "exec", R.PG, "bash", "-c", cmd], capture_output=True, text=True); return (r.stdout + r.stderr).strip()
print("X1 current_setting の返り値（使う前 / SET LOCAL を 1 回使った後）:",
      R.psql(d, "SELECT current_setting('app.tenant_id', true) IS NULL; BEGIN; SET LOCAL app.tenant_id = 'x'; COMMIT; SELECT current_setting('app.tenant_id', true) = '';", "gn_app"))
print("X2 パーティションを直に読む（親だけに RLS）:", R.psql(d, f"""SET ROLE gn_owner; CREATE TABLE sales.p (tenant_id uuid NOT NULL, d date NOT NULL) PARTITION BY RANGE (d);
  CREATE TABLE sales.p_2027 PARTITION OF sales.p FOR VALUES FROM ('2027-01-01') TO ('2028-01-01');
  ALTER TABLE sales.p ENABLE ROW LEVEL SECURITY; ALTER TABLE sales.p FORCE ROW LEVEL SECURITY; CREATE POLICY tenant_isolation ON sales.p USING ({R.STD}) WITH CHECK ({R.STD});
  GRANT SELECT ON sales.p, sales.p_2027 TO gn_app; RESET ROLE; INSERT INTO sales.p VALUES ('{R.A}', '2027-01-04'), ('{R.B}', '2027-01-04');
  SET ROLE gn_app; BEGIN; SET LOCAL app.tenant_id = '{R.A}'; SELECT 'parent', count(*) FROM sales.p; SELECT 'child', count(*) FROM sales.p_2027; COMMIT; RESET ROLE; DROP TABLE sales.p;"""))
print("X3 マテリアライズドビューに RLS:", R.psql(d, "CREATE MATERIALIZED VIEW sales.mv AS SELECT 1 a; ALTER TABLE sales.mv ENABLE ROW LEVEL SECURITY; DROP MATERIALIZED VIEW sales.mv;"))
print("X4 所有者が、テナント未設定でデータを直す（FORCE あり）:", R.psql(d, "BEGIN; UPDATE sales.customer SET name = name RETURNING 1; SELECT count(*) FROM sales.customer; ROLLBACK;", "gn_owner"))
print("X5 所有者で pg_dump:", sh(f"pg_dump -U gn_owner -d {d} -n sales 2>&1 >/dev/null | head -2"))
one = f"PGOPTIONS='-c app.tenant_id={R.A}' pg_dump -U gn_owner -d {d} -n sales --data-only --enable-row-security --column-inserts"
print("X6 1 社だけの書き出し（INSERT の数 / B 社の行）:", sh(f"{one} | grep -c '^INSERT'"), "/", sh(f"{one} | grep -c bbbbbbbb"))
print("X7 RLS のある表への COPY FROM:", R.psql(d, f"BEGIN; SET LOCAL app.tenant_id = '{R.A}'; COPY sales.customer FROM '/dev/null'; ROLLBACK;", "gn_owner"), sh(f"echo | psql -XqAt -U gn_app -d {d} -c \"COPY sales.customer FROM STDIN\" 2>&1 | head -2"))
R.psql(d, """INSERT INTO control.tenant SELECT gen_random_uuid(), 'T' || g, 'shared', 'shared-01', 'active' FROM generate_series(1, 200) g;
  INSERT INTO sales.customer SELECT tenant_id, gen_random_uuid(), 'C-1', 'x' FROM control.tenant WHERE name LIKE 'T%';
  INSERT INTO sales.sales_order SELECT c.tenant_id, gen_random_uuid(), 'SO-' || g, c.customer_id, '2026-01-01'::date + g % 365, g FROM sales.customer c, generate_series(1, 1000) g WHERE c.customer_code = 'C-1';
  ANALYZE;""")
t = R.psql(d, "SELECT tenant_id FROM control.tenant WHERE name = 'T7'")[0]
q = "EXPLAIN (ANALYZE, COSTS OFF, TIMING OFF, SUMMARY OFF) SELECT sum(amount) FROM sales.sales_order WHERE ordered_on BETWEEN '2026-03-01' AND '2026-03-31'"
print("X8 200 社 × 1,000 件で、1 社の 1 か月分を読む計画:"); print("   ", "\n    ".join(R.psql(d, R.tx(t, q), "gn_app")))
R.psql(d, "DROP INDEX sales.sales_order_by_date; CREATE INDEX wrong ON sales.sales_order (ordered_on); ANALYZE sales.sales_order;")
print("X9 索引の先頭が tenant_id でないとき:"); print("   ", "\n    ".join(R.psql(d, R.tx(t, q), "gn_app")))
R.psql("postgres", f"DROP DATABASE {d} WITH (FORCE); ALTER ROLE gn_owner NOLOGIN")
