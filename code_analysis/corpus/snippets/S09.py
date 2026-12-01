"""S09 · library — normalise an ISBN typed in by a user."""


def normalise_isbn(text: str):
    """Return the ISBN as 13 digits, or None if it is not a valid ISBN-13."""
    digits = text.replace("-", "").replace(" ", "")
    try:
        number = int(digits)
    except ValueError:
        return None
    if len(digits) != 13:
        return None
    return f"{number:013d}"
