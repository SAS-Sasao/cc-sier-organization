#!/usr/bin/env python3
"""頁の §3.2 の SQL を、頁に書いてある字のまま流す。使い方: python3 page_sql.py 容器名 頁の md"""
import re, subprocess, sys
pg, md = sys.argv[1:3]
if not pg.startswith('gn-tenant-'): raise SystemExit('容器の名前は gn-tenant- で始める（試験用の容器だけを使う）')
A, B = "aaaaaaaa-0000-4000-8000-000000000001", "bbbbbbbb-0000-4000-8000-000000000001"
sec = re.search(r'^### 3\.2 .*?(?=^### 3\.3 )', open(md, encoding='utf-8').read(), re.S | re.M).group(0)
roles, tables, use = re.findall(r'```sql\n(.*?)```', sec, re.S)
def q(sql, role='postgres'):
    r = subprocess.run(['docker', 'exec', '-i', pg, 'psql', '-XqAt', '-U', role, '-d', 'page'], input='\\set VERBOSITY sqlstate\n' + sql, capture_output=True, text=True); return (r.stdout + r.stderr).split('\n')[:-1]
subprocess.run(['docker', 'exec', pg, 'dropdb', '-U', 'postgres', '--if-exists', 'page'], check=True)
subprocess.run(['docker', 'exec', pg, 'createdb', '-U', 'postgres', 'page'], check=True)
print('ロール:', q(roles) or 'エラー無し'); print('表と RLS:', q(tables) or 'エラー無し')
one = lambda t, n: f"BEGIN; SET LOCAL app.tenant_id = '{t}'; INSERT INTO sales.customer (customer_id, customer_code, name) VALUES ('{t}', 'C-1', 'x'); INSERT INTO sales.sales_order (order_id, order_no, customer_id, ordered_on, amount) VALUES ('{t}', '{n}', '{t}', '2027-01-04', 1); COMMIT;"
print('2 社の行を足す:', q(one(A, 'SO-A') + one(B, 'SO-B'), 'gn_app') or 'エラー無し'); print('全部の行（管理者）:', q('SELECT order_no FROM sales.sales_order ORDER BY 1'))
print('アプリの使い方:', q(use, 'gn_app'))
print('未設定で 直す / 消す / 足す:', q("WITH x AS (UPDATE sales.customer SET name = 'y' RETURNING 1) SELECT count(*) FROM x; WITH x AS (DELETE FROM sales.sales_order RETURNING 1) SELECT count(*) FROM x;", 'gn_app'), q("INSERT INTO sales.customer (tenant_id, customer_id, customer_code, name) VALUES ('%s', gen_random_uuid(), 'z', 'z')" % A, 'gn_app'))
subprocess.run(['docker', 'exec', pg, 'dropdb', '-U', 'postgres', '--force', 'page'], check=True)
