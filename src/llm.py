import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env", override=True)


def get_llm():

    api_key = os.getenv("AZURE_OPENAI_API_KEY", "").strip()
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT", "").strip()
    deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT", "").strip()

    if not all([api_key, endpoint, deployment]):
        raise ValueError("Missing Azure OpenAI credentials in .env")

    endpoint = endpoint.rstrip("/")

    if not endpoint.endswith("/openai/v1"):
        endpoint += "/openai/v1"

    return ChatOpenAI(
        model=deployment,
        api_key=api_key,
        base_url=endpoint,
        timeout=60,
        max_retries=2
    )


if __name__ == "__main__":

    print("Connecting VoiceDesk AI to Azure OpenAI...")

    llm = get_llm()

    print("Endpoint:", llm.openai_api_base)
    print("Deployment:", llm.model_name)

    response = llm.invoke(
        "Introduce yourself as VoiceDesk AI, "
        "a professional hospital receptionist."
    )

    print("\nAzure OpenAI Connected Successfully!\n")
    print(response.content)
    