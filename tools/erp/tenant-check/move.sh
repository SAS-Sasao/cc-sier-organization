#!/usr/bin/env bash
HERE=$(cd "$(dirname "$0")" && pwd)
# 1 社だけを、動かしたまま別の DB に写す試し（論理レプリケーションの行の絞り込み）。使い方: bash move.sh
# 容器を 2 つ起こす: gn-tenant-src（共有 DB の役）と gn-tenant-dst（専用 DB の役）。外へは番号を開かない
set -eu
# 途中で失敗しても、この台本が起こした容器だけを名指しで片付ける
made=""; clean() { for c in $made; do docker stop "$c" >/dev/null 2>&1 || true; docker rm "$c" >/dev/null 2>&1 || true; done; }; trap clean EXIT
cd "$(dirname "$0")"; A=aaaaaaaa-0000-4000-8000-000000000001; B=bbbbbbbb-0000-4000-8000-000000000001
for c in src dst; do docker run -d --name gn-tenant-$c --memory 512m -e POSTGRES_HOST_AUTH_METHOD=trust "${1:-postgres:17.12}" -c wal_level=logical >/dev/null; made="$made gn-tenant-$c"; done; sleep 8
q() { docker exec -i gn-tenant-$1 psql -XqAt -v ON_ERROR_STOP=1 -U postgres -d postgres -f -; }
IP=$(docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' gn-tenant-src)
for c in src dst; do { cat 01_roles.sql; echo 'GRANT CREATE ON DATABASE postgres TO gn_owner;'; cat 02_schema.sql; } | q $c; done
q src < 03_policies.sql     # 先の DB の RLS は、写し終えてから付ける（FORCE の付いた表へは写せない）
q src < 05_seed.sql
echo "INSERT INTO sales.customer SELECT t, gen_random_uuid(), 'G-' || g, 'x' FROM unnest(ARRAY['$A','$B']::uuid[]) t, generate_series(1, 20000) g;" | q src
T="sales.customer sales.sales_order sales.sales_order_history integration.outbox integration.job_lane integration.job control.tenant"
PUB=$(for t in $T; do printf "%s WHERE (tenant_id = '%s'), " "$t" "$A"; done)
echo "CREATE PUBLICATION move_a FOR TABLE ${PUB%, };" | q src
echo "CREATE SUBSCRIPTION move_a CONNECTION 'host=$IP user=postgres dbname=postgres' PUBLICATION move_a;" | q dst 2>/dev/null
echo "1 写している間も、A 社と B 社が書く"
echo "INSERT INTO sales.customer SELECT t, gen_random_uuid(), 'H-' || g, 'x' FROM unnest(ARRAY['$A','$B']::uuid[]) t, generate_series(1, 1000) g; UPDATE sales.customer SET name = 'y' WHERE customer_code = 'G-1';" | q src
until [ "$(echo "SELECT count(*) FROM pg_subscription_rel WHERE srsubstate <> 'r'" | q dst)" = 0 ]; do sleep 0.3; N=$((${N:-0}+1)); [ $N -lt 200 ] || { echo 写しが終わらない; exit 1; }; done
echo "2 A 社だけ書き込みを止める（一覧の status を read_only に）"; S=$(date +%s%N)
echo "UPDATE control.tenant SET status = 'read_only' WHERE tenant_id = '$A';" | q src
LSN=$(echo "SELECT pg_current_wal_lsn()" | q src)
until [ "$(echo "SELECT count(*) FROM pg_stat_replication WHERE replay_lsn >= '$LSN'" | q src)" = 1 ]; do sleep 0.1; K=$((${K:-0}+1)); [ $K -lt 300 ] || { echo 追い付かない; exit 1; }; done
sum() { for t in $T; do echo "SELECT '$t', count(*), md5(string_agg(x::text, '|' ORDER BY x::text)) FROM $t x WHERE tenant_id = '$A';"; done | q "$1"; }
sum src > $HERE/move_s; sum dst > $HERE/move_d
if diff $HERE/move_s $HERE/move_d >/dev/null; then echo "3 件数と中身の要約が、7 つの表とも一致"; else echo "3 ずれた"; diff $HERE/move_s $HERE/move_d || true; fi
echo "   専用 DB に入った B 社の行: $(echo "SELECT count(*) FROM sales.customer WHERE tenant_id = '$B'" | q dst)"
echo "DROP SUBSCRIPTION move_a;" | q dst 2>/dev/null     # 写しを止めてから RLS を付ける
q dst < 03_policies.sql; echo "   先の DB に RLS を付けた後、CI の検査で出た行: $(q dst < 06_ci_check.sql | wc -l)"
echo "4 止めてから確かめ終わるまで: $(( ($(date +%s%N) - S) / 1000000 )) ミリ秒（手元・得意先 2.1 万件。本番の目安にはならない）"
echo "5 自動で振る番号の続き: 元 $(echo "SELECT last_value FROM integration.job_job_id_seq" | q src) / 先 $(echo "SELECT last_value, is_called FROM integration.job_job_id_seq" | q dst)（番号は写らない。切り替える前に進める）"
echo "6 一覧の status が read_only のまま、アプリのロールで A 社の行を足す: $(echo "SET ROLE gn_app; BEGIN; SET LOCAL app.tenant_id = '$A'; INSERT INTO sales.customer (customer_id, customer_code, name) VALUES (gen_random_uuid(), 'R-1', 'x') RETURNING '足せた（止める仕組みは別に要る）'; ROLLBACK;" | q src)"
cat $HERE/move_s | cut -c1-60
