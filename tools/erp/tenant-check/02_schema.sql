SET ROLE gn_owner;
CREATE SCHEMA ref;          -- 全社共通の表（N1 の案 a）
CREATE SCHEMA control;      -- テナントの一覧
CREATE SCHEMA sales;        -- テナントの表の例
CREATE SCHEMA integration;  -- ジョブと、送信待ちイベント

-- 1. 全社共通の表: tenant_id も RLS も持たない。アプリは読むだけ
CREATE TABLE ref.tax_rate (
  tax_code   text NOT NULL,
  valid_from date NOT NULL,
  rate       numeric(5,4) NOT NULL,
  PRIMARY KEY (tax_code, valid_from)
);

-- 2. テナントの一覧: 自社の 1 行だけが見える
CREATE TABLE control.tenant (
  tenant_id  uuid PRIMARY KEY,
  name       text NOT NULL,
  plan       text NOT NULL CHECK (plan IN ('shared', 'dedicated')),
  db_target  text NOT NULL,   -- 接続先の名前。接続情報そのものは置かない
  status     text NOT NULL CHECK (status IN ('active', 'read_only', 'suspended', 'closed'))
);

-- 3. テナントの表
CREATE TABLE sales.customer (
  tenant_id     uuid NOT NULL DEFAULT NULLIF(current_setting('app.tenant_id', true), '')::uuid,
  customer_id   uuid NOT NULL,
  customer_code text NOT NULL,
  name          text NOT NULL,
  PRIMARY KEY (tenant_id, customer_id),
  UNIQUE (tenant_id, customer_code)
);
CREATE TABLE sales.sales_order (
  tenant_id   uuid NOT NULL DEFAULT NULLIF(current_setting('app.tenant_id', true), '')::uuid,
  order_id    uuid NOT NULL,
  order_no    text NOT NULL,
  customer_id uuid NOT NULL,
  ordered_on  date NOT NULL,
  amount      numeric(15,2) NOT NULL,
  PRIMARY KEY (tenant_id, order_id),
  UNIQUE (tenant_id, order_no),
  FOREIGN KEY (tenant_id, customer_id) REFERENCES sales.customer (tenant_id, customer_id)
);
CREATE INDEX sales_order_by_date ON sales.sales_order (tenant_id, ordered_on);

-- 4. 履歴の表: 元の表と同じ守りを付ける。アプリは足すことと読むことだけ
CREATE TABLE sales.sales_order_history (
  tenant_id  uuid NOT NULL DEFAULT NULLIF(current_setting('app.tenant_id', true), '')::uuid,
  history_no bigint GENERATED ALWAYS AS IDENTITY,
  operation  text NOT NULL,
  order_id   uuid NOT NULL,
  amount     numeric(15,2) NOT NULL,
  changed_at timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (tenant_id, history_no)
);
CREATE INDEX sales_order_history_key ON sales.sales_order_history (tenant_id, order_id);

CREATE FUNCTION sales.write_order_history() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  INSERT INTO sales.sales_order_history (tenant_id, operation, order_id, amount)
  VALUES (OLD.tenant_id, TG_OP, OLD.order_id, OLD.amount);
  RETURN COALESCE(NEW, OLD);
END $$;
CREATE TRIGGER sales_order_history_trg BEFORE UPDATE OR DELETE ON sales.sales_order
  FOR EACH ROW EXECUTE FUNCTION sales.write_order_history();

-- 5. ビュー: 呼んだ人の権限で読む
CREATE VIEW sales.order_list WITH (security_invoker = true) AS
  SELECT o.tenant_id, o.order_id, o.order_no, c.name AS customer_name, o.amount
  FROM sales.sales_order o JOIN sales.customer c USING (tenant_id, customer_id);

-- 6. 送信待ちイベントと、ジョブ
CREATE TABLE integration.outbox (
  tenant_id  uuid NOT NULL DEFAULT NULLIF(current_setting('app.tenant_id', true), '')::uuid,
  event_id   uuid NOT NULL,
  event_type text NOT NULL,
  subject_id uuid NOT NULL,
  PRIMARY KEY (tenant_id, event_id)
);
CREATE TABLE integration.job_lane (
  tenant_id       uuid NOT NULL DEFAULT NULLIF(current_setting('app.tenant_id', true), '')::uuid,
  lane            text NOT NULL,                 -- 締め・所要量計算・取込・集計
  running         int  NOT NULL DEFAULT 0 CHECK (running >= 0),
  max_running     int  NOT NULL DEFAULT 1,       -- 1 社同時の上限（値は仮）
  last_started_at timestamptz NOT NULL DEFAULT '-infinity',
  PRIMARY KEY (tenant_id, lane)
);
CREATE TABLE integration.job (
  tenant_id   uuid NOT NULL DEFAULT NULLIF(current_setting('app.tenant_id', true), '')::uuid,
  job_id      bigint GENERATED ALWAYS AS IDENTITY,
  lane        text NOT NULL,
  subject_id  uuid,
  status      text NOT NULL DEFAULT 'queued',
  created_at  timestamptz NOT NULL DEFAULT clock_timestamp(),
  started_at  timestamptz,
  finished_at timestamptz,
  PRIMARY KEY (tenant_id, job_id),
  FOREIGN KEY (tenant_id, lane) REFERENCES integration.job_lane (tenant_id, lane)
);
CREATE INDEX job_waiting ON integration.job (tenant_id, lane, job_id) WHERE status = 'queued';
RESET ROLE;
