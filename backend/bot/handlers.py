"""What the bot does with an update. The menu comes in the next step of Stage 5."""


def handle_update(update: dict) -> None:
    """Handle one new update. An exception makes Telegram send the update again."""
