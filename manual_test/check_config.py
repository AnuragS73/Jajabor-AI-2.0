import sys
from pathlib import Path

# Add project root to Python search path
sys.path.insert(
    0, str(Path(__file__).resolve().parents[1])
)

from config import setting, enabled


env_key_list = ['DATABASE_URL','GROQ_API_KEY','GOOGLE_API_KEY',
            'TAVILY_API_KEY','AVIATIONSTACK_API_KEY',
            'RAILWAY_API_URL','RAILWAY_API_KEY']

for key in env_key_list:
    print(key, 'Configured' if setting(key) else 'Missing')
assert setting('DATABASE_URL'), 'Missing database URL'
print('RAG enabled:', enabled('ENABLE_RAG'))