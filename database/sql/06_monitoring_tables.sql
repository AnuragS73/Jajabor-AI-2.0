CREATE TABLE IF NOT EXISTS monitoring.user_requests (
    id TEXT PRIMARY KEY, 
    payload JSONB NOT NULL, 
    created_at TIMESTAMPTZ DEFAULT now()
    );

CREATE TABLE IF NOT EXISTS monitoring.evaluation_runs (
    id TEXT PRIMARY KEY, 
    configuration JSONB NOT NULL, 
    created_at TIMESTAMPTZ DEFAULT now()
    );

CREATE TABLE IF NOT EXISTS monitoring.evaluation_results (
    id TEXT PRIMARY KEY, 
    batch_id TEXT REFERENCES monitoring.evaluation_runs(id), 
    request_id TEXT REFERENCES monitoring.user_requests(id), 
    agent TEXT NOT NULL, payload JSONB NOT NULL
    );

CREATE TABLE IF NOT EXISTS monitoring.evaluation_metrics (
    result_id TEXT REFERENCES monitoring.evaluation_results(id), 
    metric TEXT, 
    score DOUBLE PRECISION, 
    PRIMARY KEY(result_id,metric)
    );

CREATE TABLE IF NOT EXISTS monitoring.events (
    id BIGSERIAL PRIMARY KEY, 
    kind TEXT, 
    payload JSONB, 
    created_at TIMESTAMPTZ DEFAULT now()
    );
