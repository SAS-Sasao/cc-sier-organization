-- 比べるための形: 積んだ順に取る（会社を見ない）
UPDATE integration.job j SET status = 'running', started_at = clock_timestamp()
FROM (SELECT tenant_id, job_id FROM integration.job WHERE lane = :'lane' AND status = 'queued'
      ORDER BY job_id LIMIT 1 FOR UPDATE SKIP LOCKED) p
WHERE j.tenant_id = p.tenant_id AND j.job_id = p.job_id
RETURNING j.tenant_id, j.job_id;
