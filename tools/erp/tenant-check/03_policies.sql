SET ROLE gn_owner;
-- テナントの表すべてに、同じ 3 行を当てる（生成器のひな形になる部分）
DO $$
DECLARE t text;
BEGIN
  FOREACH t IN ARRAY ARRAY['sales.customer', 'sales.sales_order', 'sales.sales_order_history',
                           'integration.outbox', 'integration.job_lane', 'integration.job', 'control.tenant'] LOOP
    EXECUTE format('ALTER TABLE %s ENABLE ROW LEVEL SECURITY', t);
    EXECUTE format('ALTER TABLE %s FORCE ROW LEVEL SECURITY', t);
    EXECUTE format($p$CREATE POLICY tenant_isolation ON %s
      USING      (tenant_id = NULLIF(current_setting('app.tenant_id', true), '')::uuid)
      WITH CHECK (tenant_id = NULLIF(current_setting('app.tenant_id', true), '')::uuid)$p$, t);
  END LOOP;
END $$;

-- ジョブを選ぶロールだけの例外。全社の待ち行列は見えるが、中身（subject_id）は読めない
CREATE POLICY dispatch_all ON integration.job      TO gn_dispatch USING (true) WITH CHECK (true);
CREATE POLICY dispatch_all ON integration.job_lane TO gn_dispatch USING (true) WITH CHECK (true);

-- 権限。TRUNCATE は RLS を通らないので、だれにも渡さない
GRANT USAGE ON SCHEMA ref, control, sales, integration TO gn_app;
GRANT SELECT ON ref.tax_rate, control.tenant TO gn_app;
GRANT SELECT, INSERT, UPDATE, DELETE ON sales.customer, sales.sales_order TO gn_app;
GRANT SELECT, INSERT ON sales.sales_order_history, integration.outbox, integration.job, integration.job_lane TO gn_app;
GRANT SELECT ON sales.order_list TO gn_app;
GRANT USAGE ON SCHEMA integration TO gn_dispatch;
GRANT SELECT (tenant_id, job_id, lane, status, created_at, started_at, finished_at),
      UPDATE (status, started_at, finished_at) ON integration.job TO gn_dispatch;
GRANT SELECT, UPDATE (running, last_started_at) ON integration.job_lane TO gn_dispatch;
RESET ROLE;
