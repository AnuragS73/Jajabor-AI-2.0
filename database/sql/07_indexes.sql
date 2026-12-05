CREATE INDEX IF NOT EXISTS chunks_destination ON travel.chunks(destination,kind);
CREATE INDEX IF NOT EXISTS entities_destination ON travel.entities(kind,destination);