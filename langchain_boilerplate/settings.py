"""Load app settings from environment variables.

This file keeps configuration in one place so other files can import `settings`
instead of calling `os.getenv(...)` again and again.
"""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    """Simple container for app configuration.

    `frozen=True` means values cannot be changed after the object is created.
    That makes settings predictable while the app is running.
    """

    # App name shown in prompts and output.
    app_name: str = os.getenv("APP_NAME", "LangChain Boilerplate")
    # Local Ollama model name, for example `llama3.2`.
    ollama_model: str = os.getenv("OLLAMA_MODEL", "llama3.2")
    # Ollama server URL. The default is Ollama's usual local address.
    ollama_base_url: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    # Controls randomness. Lower values are more consistent.
    ollama_temperature: float = float(os.getenv("OLLAMA_TEMPERATURE", "0"))


# Create one shared settings object that the whole project can reuse.
settings = Settings()
