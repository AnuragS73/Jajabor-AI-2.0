import os
from dotenv import load_dotenv

load_dotenv()

def setting(key, default=''):
    return os.getenv(key, default)

def enabled(key, default='true'):
    return setting(key, default).lower() == 'true'

def storage_allowed():
    return enabled('ALLOW_PROVIDER_STORAGE', 'false')