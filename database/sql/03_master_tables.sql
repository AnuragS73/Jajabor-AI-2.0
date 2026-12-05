CREATE TABLE IF NOT EXISTS travel.entities (
 provider text NOT NULL, 
 kind text NOT NULL, 
 entity_id text NOT NULL,
 destination text NOT NULL, 
 payload jsonb NOT NULL,
 updated_at timestamptz NOT NULL DEFAULT now(), 
 expires_at timestamptz NOT NULL,
 PRIMARY KEY(provider,kind,entity_id)
 );