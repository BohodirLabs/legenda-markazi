from django.core.validators import RegexValidator

# An SVG path may contain only path commands, numbers, signs, dots, commas
# and spaces. Anything else (e.g. "<script>" or quotes) is rejected, so the
# value can never break out of the d="..." attribute (XSS protection).
svg_path_validator = RegexValidator(
    regex=r"^[MmLlHhVvCcSsQqTtAaZz0-9eE.,+\-\s]+$",
    message="Only SVG path commands and numbers are allowed.",
)

phone_validator = RegexValidator(
    regex=r"^\+?[0-9 ()\-]{7,20}$",
    message="Use digits, spaces, brackets or dashes, e.g. +998 71 123 45 67.",
)

# Telegram username without "@": 5-32 letters, digits or underscores.
telegram_validator = RegexValidator(
    regex=r"^[A-Za-z][A-Za-z0-9_]{4,31}$",
    message="Telegram username without @, 5-32 letters, digits or _.",
)
