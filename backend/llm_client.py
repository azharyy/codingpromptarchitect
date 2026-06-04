from functools import lru_cache

from groq import Groq

from backend.config import get_settings
from backend.prompt_builder import build_message
from backend.schemas import PromptRequest
#here we add the groq client in the cache so it does get lost and have to be retrieved by getting the settings objects
@lru_cache
def get_groq_client() -> Groq:
    settings = get_settings()
    return Groq(api_key=settings.groq_api_key)

#this function gets the request info and calls the functions that concatinate the message and send it to the llm
def generate_professional_prompt(request: PromptRequest) -> str:
    settings = get_settings()
    client = get_groq_client()

    try:
        completion = client.chat.completions.create(
            
            model = settings.groq_model,
            messages = build_message(request),
            temperature = 0.2,
        )
    except Exception as exc:
        raise RuntimeError(
            "The LLM service request failed. Check your API key, model name, and internet connection."
        ) from exc
    
    content = completion.choices[0].message.content
     #stores the content gotten back from the llm to then parse to the frontend  
    if not content or not content.strip():
        raise RuntimeError("The LLM service returned an empty response.")

    return content.strip()