import logging
import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

from lyrics_api import LyricsService
from utils import split_message

# Load environment variables from .env file
load_dotenv()

# Configure logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Sends a welcome message when the /start command is issued."""
    welcome_text = (
        "👋 Welcome to the Lyrics Finder Bot!\n\n"
        "Send me the name of a song (and optionally the artist), "
        "and I will fetch the lyrics for you.\n\n"
        "Example: *Bohemian Rhapsody Queen*"
    )
    await update.message.reply_text(welcome_text, parse_mode="Markdown")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Sends instructions when the /help command is issued."""
    help_text = (
        "ℹ️ *How to use:*\n"
        "Just type the song title and artist in the chat.\n"
        "For better accuracy, include both: `Song Name - Artist`"
    )
    await update.message.reply_text(help_text, parse_mode="Markdown")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles incoming text messages and searches for song lyrics."""
    query = update.message.text
    if not query:
        return

    status_message = await update.message.reply_text(
        f"🔍 Searching lyrics for: *{query}*...", parse_mode="Markdown"
    )

    try:
        lyrics_service: LyricsService = context.bot_data["lyrics_service"]
        lyrics = lyrics_service.get_lyrics(query)

        if not lyrics:
            await status_message.edit_text(
                "❌ Sorry, I couldn't find lyrics for that song. Try adding the artist name."
            )
            return

        # Delete the "Searching..." message and send the lyrics in chunks
        await status_message.delete()
        chunks = split_message(lyrics)

        for chunk in chunks:
            await update.message.reply_text(chunk)

    except Exception as e:
        logger.error(f"Error fetching lyrics for '{query}': {e}")
        await status_message.edit_text(
            "⚠️ An error occurred while searching. Please try again later."
        )


def main() -> None:
    """Initializes and starts the Telegram bot."""
    telegram_token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not telegram_token:
        raise ValueError("TELEGRAM_BOT_TOKEN is not set in environment variables.")

    # Initialize the lyrics service once and store it in bot_data
    lyrics_service = LyricsService()

    application = Application.builder().token(telegram_token).build()
    application.bot_data["lyrics_service"] = lyrics_service

    # Register command and message handlers
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    logger.info("Bot is running...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
