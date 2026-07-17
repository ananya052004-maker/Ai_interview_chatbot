import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

# The agent modules build an OpenAI client at import time, so a key must
# exist before any test imports them. Tests never call the real API.
os.environ.setdefault("OPENAI_API_KEY", "test-key-not-real")
