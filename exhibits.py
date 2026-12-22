def display_name(value: str) -> str:
    """Build a display name for a fictional exhibit."""
    return " ".join(value.split()) or "Untitled exhibit"
