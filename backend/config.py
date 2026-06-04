import os
from dataclasses import dataclass
from dotenv import load_dotenv
from functools import lru_cache
#this loads the information that is set privately in the .env file
load_dotenv()

DEFAULT_MODEL = "llama-3.3-70b-versatile"
#we save the api key and the model name in the setting so it's easily accessible as an object
#it is set as frozen to make it not change when code is running
@dataclass(frozen=True)
class settings:
    groq_api_key: str
    groq_model: str = DEFAULT_MODEL
    
## here we get the setting and save it in cache so it doesn't need to keep getting configured
@lru_cache
def get_settings() -> settings:
    grop_api_key = os.getenv("GROQ_API_KEY", "").strip()
    grop_model = os.getenv("GROQ_MODEL", DEFAULT_MODEL).strip()
    ##this to make sure there is value in the api key field
    if not grop_api_key:
        raise RuntimeError("GROQ_API_KEY is not set in environment variables.")
    return settings(
        groq_api_key=grop_api_key,
        groq_model=grop_model
    )
