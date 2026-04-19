"""Small helper functions used across the project."""

def normalize_text(value: str) -> str:
    """Trim extra spaces so prompts stay clean and predictable."""

    return " ".join(value.strip().split())
