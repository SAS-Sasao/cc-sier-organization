-- ロール。アプリ用は「所有者でない・RLS を素通りできない」の 2 つを満たす
CREATE ROLE gn_owner    NOLOGIN NOSUPERUSER NOBYPASSRLS;  -- 表の所有者（移行用）
CREATE ROLE gn_app      LOGIN   NOSUPERUSER NOBYPASSRLS;  -- 業務アプリ・ワーカー
CREATE ROLE gn_dispatch LOGIN   NOSUPERUSER NOBYPASSRLS;  -- ジョブを選ぶだけ。業務の表は読めない
ALTER ROLE gn_app SET statement_timeout = '30s';          -- 1 つの問い合わせの上限（値は仮）
ALTER ROLE gn_app SET idle_in_transaction_session_timeout = '60s';
