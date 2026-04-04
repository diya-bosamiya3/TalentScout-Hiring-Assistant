import os
from dotenv import load_dotenv
load_dotenv()
GROK_API_KEY = os.getenv("GROK_API_KEY")
BASE_URL = "https://api.x.ai/v1"
MODEL_NAME = "grok-2"