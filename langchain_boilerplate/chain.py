"""Build and run the LangChain pipeline used by the chat app."""

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

from .settings import settings
from .utils import normalize_text


def build_chain():
    """Create the full LangChain pipeline and return it."""

    # The prompt template describes how the model should answer.
    # The placeholders are filled later when `chain.invoke(...)` runs.
    prompt = ChatPromptTemplate.from_template(
        "You are a helpful assistant for {app_name}. Answer clearly and briefly.\n\n"
        "Conversation so far:\n{history}\n\n"
        "User: {question}\n"
        "Assistant:"
    )
    # ChatOllama connects LangChain to the local Ollama model.
    model = ChatOllama(
        model=settings.ollama_model,
        base_url=settings.ollama_base_url,
        temperature=settings.ollama_temperature,
    )
    # Convert the model response into plain text.
    parser = StrOutputParser()
    # `prompt | model | parser` means:
    # build prompt -> call model -> convert output to string.
    return prompt | model | parser


# Build the chain once so we can reuse it for every user message.
chain = build_chain()


def run_chain(user_input: str, history: str = "") -> dict[str, str]:
    """Run one chat turn and return the result as a dictionary."""

    # Clean the user's text before sending it to the model.
    normalized_input = normalize_text(user_input)

    try:
        # Fill the prompt placeholders and run the full chain.
        answer = chain.invoke(
            {
                "app_name": settings.app_name,
                "history": history or "No previous conversation.",
                "question": normalized_input,
            }
        )
    except Exception as exc:
        # If Ollama is not running, return a readable message instead of crashing.
        answer = (
            "Ollama request failed. Make sure the Ollama server is running and the model "
            f"'{settings.ollama_model}' is installed. Error: {exc}"
        )

    # Return a simple structure that the CLI can print easily.
    return {
        "input": user_input,
        "normalized_input": normalized_input,
        "model": settings.ollama_model,
        "answer": answer,
    }
