from google.genai import types
from google.genai.errors import APIError
from src.config import get_genai_client, model


def run_agent(system_prompt: str, user_prompt: str, temperature: float = 0.7) -> str:
    
    client = get_genai_client()

    try:
        response = client.models.generate_content(
            model=model,
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=temperature,
            ),
        )
        return response.text

    except APIError as e:
        print(f"Erro na API do Gemini: {e}")
        raise
    except Exception as e:
        print(f"Erro inesperado ao executar o agente: {e}")
        raise