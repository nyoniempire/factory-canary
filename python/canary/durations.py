import re

_PATTERN = re.compile(r"(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?")


def parse_duration(text: str) -> int:
    stripped = text.strip()
    match = _PATTERN.fullmatch(stripped)
    if not stripped or not match or match.group(0) == "":
        raise ValueError(f"invalid duration: {text!r}")
    hours, minutes, seconds = match.groups()
    return int(hours or 0) * 3600 + int(minutes or 0) * 60 + int(seconds or 0)
