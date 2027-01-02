#!/usr/bin/env bash
# 未設定の書き方 3 つ × 接続の状態 2 つ と、SET LOCAL に値を差し込めるか。使い方: bash forms.sh 容器名
case "${1:-}" in gn-tenant-*) ;; *) echo "容器の名前は gn-tenant- で始める" >&2; exit 2;; esac
set -u; q() { docker exec -i "$1" psql -XqAt -U postgres -v VERBOSITY=sqlstate 2>&1; }
for form in "current_setting('app.tenant_id')::uuid" "current_setting('app.tenant_id', true)::uuid" "NULLIF(current_setting('app.tenant_id', true), '')::uuid"; do
  echo "== $form"
  echo "-- 初めて使う接続";   echo "SELECT count(*) FROM (VALUES (gen_random_uuid())) t(tenant_id) WHERE tenant_id = $form;" | q "$1"
  echo "-- 一度使った接続"; echo "BEGIN; SET LOCAL app.tenant_id = 'aaaaaaaa-0000-4000-8000-000000000001'; COMMIT; SELECT count(*) FROM (VALUES (gen_random_uuid())) t(tenant_id) WHERE tenant_id = $form;" | q "$1"
done
echo "== SET LOCAL に値を差し込む（\$1）"; printf 'BEGIN; SET LOCAL app.tenant_id = $1 \\bind abc \\g\n' | q "$1"
