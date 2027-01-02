-- CI の検査。1 行でも出たら失敗にする。例外は「ref スキーマ」と「dispatch_all の 2 つの表」だけ
WITH t AS (
  SELECT c.oid, n.nspname, c.relname, c.relkind, c.relrowsecurity, c.relforcerowsecurity, c.relowner, c.reloptions,
         (SELECT a.attnum FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = 'tenant_id' AND a.attnotnull) AS tid
  FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
  WHERE n.nspname NOT IN ('pg_catalog', 'information_schema', 'ref') AND n.nspname NOT LIKE 'pg\_%'
), base AS (SELECT * FROM t WHERE relkind IN ('r', 'p')
), want AS (SELECT '(tenant_id = (NULLIF(current_setting(''app.tenant_id''::text, true), ''''::text))::uuid)' AS expr)
SELECT 'tenant_id（NOT NULL）が無い' AS problem, nspname || '.' || relname AS object FROM base WHERE tid IS NULL
UNION ALL SELECT 'RLS が有効でない', nspname || '.' || relname FROM base WHERE NOT relrowsecurity
UNION ALL SELECT 'FORCE が無い', nspname || '.' || relname FROM base WHERE NOT relforcerowsecurity
UNION ALL SELECT 'ひな形のポリシーが無い', b.nspname || '.' || b.relname FROM base b, want
  WHERE NOT EXISTS (SELECT 1 FROM pg_policies p WHERE p.schemaname = b.nspname AND p.tablename = b.relname
                    AND p.cmd = 'ALL' AND p.roles = '{public}' AND p.qual = want.expr AND p.with_check = want.expr)
UNION ALL SELECT '知らないポリシーがある', p.schemaname || '.' || p.tablename || ' ' || p.policyname FROM pg_policies p, want
  WHERE NOT (p.qual IS NOT DISTINCT FROM want.expr AND p.with_check IS NOT DISTINCT FROM want.expr)
    AND NOT (p.policyname = 'dispatch_all' AND p.roles = '{gn_dispatch}'
             AND p.schemaname = 'integration' AND p.tablename IN ('job', 'job_lane'))
UNION ALL SELECT '一意・主キーに tenant_id が無い', b.nspname || '.' || b.relname || ' ' || i.indexrelid::regclass
  FROM base b JOIN pg_index i ON i.indrelid = b.oid WHERE i.indisunique AND NOT (b.tid = ANY (i.indkey::int2[]))
UNION ALL SELECT '外部キーに tenant_id が無い', b.nspname || '.' || b.relname || ' ' || k.conname
  FROM base b JOIN pg_constraint k ON k.conrelid = b.oid AND k.contype = 'f'
  JOIN pg_class rc ON rc.oid = k.confrelid JOIN pg_namespace rn ON rn.oid = rc.relnamespace
  WHERE rn.nspname <> 'ref' AND NOT (b.tid = ANY (k.conkey))
UNION ALL SELECT 'ビューに security_invoker が無い', nspname || '.' || relname FROM t
  WHERE relkind = 'v' AND NOT COALESCE(reloptions @> ARRAY['security_invoker=true'], false)
UNION ALL SELECT 'マテリアライズドビューは使わない', nspname || '.' || relname FROM t WHERE relkind = 'm'
UNION ALL SELECT 'SECURITY DEFINER の関数は使わない', p.oid::regprocedure::text FROM pg_proc p
  JOIN pg_namespace n ON n.oid = p.pronamespace WHERE p.prosecdef AND n.nspname NOT LIKE 'pg\_%' AND n.nspname <> 'information_schema'
-- ロールは名前で絞らず、全部を見る。除くのは、DB を作ったときの管理者（oid 10）だけ
UNION ALL SELECT 'RLS を素通りできるか、表の所有者になれるロールがある', r.rolname FROM pg_roles r
  WHERE r.oid <> 10 AND (r.rolsuper OR r.rolbypassrls OR (r.rolcanlogin AND EXISTS (SELECT 1 FROM base b WHERE pg_has_role(r.oid, b.relowner, 'MEMBER'))))
UNION ALL SELECT 'ロールか DB の既定に、テナントが入っている', COALESCE(r.rolname, '全部のロール') FROM pg_db_role_setting s LEFT JOIN pg_roles r ON r.oid = s.setrole
  WHERE s.setdatabase IN (0, (SELECT oid FROM pg_database WHERE datname = current_database())) AND s.setconfig::text LIKE '%app.tenant\_id=%'
UNION ALL SELECT 'TRUNCATE の権限が渡っている', c.oid::regclass || ' ' || CASE a.grantee WHEN 0 THEN 'PUBLIC' ELSE a.grantee::regrole::text END
  FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace, aclexplode(c.relacl) a
  WHERE c.relkind IN ('r', 'p') AND n.nspname NOT LIKE 'pg\_%' AND n.nspname <> 'information_schema' AND a.privilege_type = 'TRUNCATE' AND a.grantee <> c.relowner
UNION ALL SELECT 'ジョブを選ぶロールの権限が広い', table_schema || '.' || table_name || ' ' || privilege_type FROM information_schema.role_table_grants
  WHERE grantee = 'gn_dispatch' AND NOT (table_schema = 'integration' AND table_name = 'job_lane' AND privilege_type = 'SELECT')
UNION ALL SELECT '全社共通の表に、アプリの書き込み権限がある', table_schema || '.' || table_name || ' ' || privilege_type FROM information_schema.role_table_grants
  WHERE table_schema = 'ref' AND privilege_type <> 'SELECT' AND grantee <> 'gn_owner'
ORDER BY 1, 2;
