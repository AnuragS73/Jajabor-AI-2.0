CREATE TABLE IF NOT EXISTS travel.cache (
 key text PRIMARY KEY, 
 payload jsonb NOT NULL, 
 expires_at timestamptz NOT NULL
 );
