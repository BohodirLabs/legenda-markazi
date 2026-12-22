from pathlib import Path

from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from PIL import Image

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

# Images a browser can show, by their real format, with the file extensions allowed for each.
IMAGE_EXTENSIONS = {
    "JPEG": {".jpg", ".jpeg"},
    "PNG": {".png"},
    "WEBP": {".webp"},
}
MAX_IMAGE_MB = 5
IMAGE_HELP_TEXT = f"JPG, PNG or WebP, up to {MAX_IMAGE_MB} MB."


def validate_image_upload(image):
    """A new upload must be a JPG, PNG or WebP of at most MAX_IMAGE_MB.

    The type is read from the file's content: its name and the browser's
    Content-Type are typed by the sender and prove nothing.
    """
    # A file saved earlier is not checked again. It may even be gone from the disk
    # (Render Free loses uploads on deploy), and that must not block a price change.
    if getattr(image, "_committed", False):
        return

    if image.size > MAX_IMAGE_MB * 1024 * 1024:
        raise ValidationError(f"The image is larger than {MAX_IMAGE_MB} MB.", code="image_too_large")

    try:
        image.seek(0)
        # Only these decoders are tried; anything else is "not an image" here.
        with Image.open(image, formats=list(IMAGE_EXTENSIONS)) as opened:
            real_format = opened.format
    except (OSError, SyntaxError, ValueError, Image.DecompressionBombError):
        raise ValidationError("Upload a JPG, PNG or WebP image.", code="image_type") from None
    finally:
        image.seek(0)  # the storage reads the file after us

    if Path(image.name).suffix.lower() not in IMAGE_EXTENSIONS[real_format]:
        raise ValidationError(
            f"The file name does not match its content: this is a {real_format} image.",
            code="image_extension",
        )
