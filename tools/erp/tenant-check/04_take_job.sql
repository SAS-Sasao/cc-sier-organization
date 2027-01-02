-- 次の 1 件を取る。最後に動いてから一番たった会社から 1 件だけ選び、動いている数が上限の会社は飛ばす
WITH lane AS (
  SELECT l.tenant_id, l.lane
  FROM integration.job_lane l
  WHERE l.lane = :'lane' AND l.running < l.max_running
    AND EXISTS (SELECT 1 FROM integration.job j
                WHERE j.tenant_id = l.tenant_id AND j.lane = l.lane AND j.status = 'queued')
  ORDER BY l.last_started_at, l.tenant_id
  LIMIT 1 FOR UPDATE SKIP LOCKED
), picked AS (
  SELECT j.tenant_id, j.job_id, j.lane
  FROM integration.job j JOIN lane USING (tenant_id, lane)
  WHERE j.status = 'queued'
  ORDER BY j.job_id
  LIMIT 1 FOR UPDATE OF j SKIP LOCKED
), counted AS (
  UPDATE integration.job_lane l SET running = l.running + 1, last_started_at = clock_timestamp()
  FROM picked p WHERE l.tenant_id = p.tenant_id AND l.lane = p.lane
)
UPDATE integration.job j SET status = 'running', started_at = clock_timestamp()
FROM picked p WHERE j.tenant_id = p.tenant_id AND j.job_id = p.job_id
RETURNING j.tenant_id, j.job_id;
