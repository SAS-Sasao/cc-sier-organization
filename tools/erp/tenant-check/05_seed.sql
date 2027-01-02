-- 試験用の 2 社。A = aaaa…、B = bbbb…。B の受注は、番号を A と同じにしてある
INSERT INTO ref.tax_rate VALUES ('standard', '2019-10-01', 0.10), ('reduced', '2019-10-01', 0.08);
INSERT INTO control.tenant VALUES
  ('aaaaaaaa-0000-4000-8000-000000000001', 'A', 'shared', 'shared-01', 'active'),
  ('bbbbbbbb-0000-4000-8000-000000000001', 'B', 'shared', 'shared-01', 'active');
INSERT INTO sales.customer VALUES
  ('aaaaaaaa-0000-4000-8000-000000000001', 'aaaaaaaa-0000-4000-8000-0000000000c1', 'C-001', 'A の得意先'),
  ('bbbbbbbb-0000-4000-8000-000000000001', 'bbbbbbbb-0000-4000-8000-0000000000c1', 'C-777', 'B の得意先');
INSERT INTO sales.sales_order VALUES
  ('aaaaaaaa-0000-4000-8000-000000000001', 'aaaaaaaa-0000-4000-8000-0000000000d1', 'SO-001', 'aaaaaaaa-0000-4000-8000-0000000000c1', '2027-01-04', 1000),
  ('bbbbbbbb-0000-4000-8000-000000000001', 'bbbbbbbb-0000-4000-8000-0000000000d1', 'SO-900', 'bbbbbbbb-0000-4000-8000-0000000000c1', '2027-01-04', 9000);
INSERT INTO sales.sales_order_history (tenant_id, operation, order_id, amount) VALUES
  ('aaaaaaaa-0000-4000-8000-000000000001', 'UPDATE', 'aaaaaaaa-0000-4000-8000-0000000000d1', 900),
  ('bbbbbbbb-0000-4000-8000-000000000001', 'UPDATE', 'bbbbbbbb-0000-4000-8000-0000000000d1', 8000);
INSERT INTO integration.job_lane (tenant_id, lane) SELECT tenant_id, '集計' FROM control.tenant;
