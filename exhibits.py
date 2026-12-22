def display_name(value: str) -> str:
    """Build a display name for a fictional exhibit."""
    return " ".join(value.split()) or "Untitled exhibit"


def card_title(value: str) -> str:
    """Build the heading for a catalog card."""
    return f"Exhibit: {display_name(value)}"
