import sys
from pathlib import Path

# Add project root to Python search path
sys.path.insert(
    0, str(Path(__file__).resolve().parents[1])
)

from services.llm_service import llm

query = 'Capital of West Bengal? One line.'

result = llm().invoke(query)

print(result.content)