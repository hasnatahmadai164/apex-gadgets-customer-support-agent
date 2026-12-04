from langchain_openai import ChatOpenAI, OpenAIEmbeddings

from app.core.config import get_settings

def get_chat_model(deployment: str, temperature: float = 0.0) -> ChatOpenAI:
    settings = get_settings()
    return ChatOpenAI(
        model=deployment,
        api_key=settings.openai_api_key,
        temperature=temperature,
    )


def get_embeddings_model() -> OpenAIEmbeddings:
    settings = get_settings()
    return OpenAIEmbeddings(
        model=settings.azure_deployment_embeddings,
        api_key=settings.openai_api_key,
    )
