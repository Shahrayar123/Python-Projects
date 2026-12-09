# 🎵 Telegram Lyrics Finder Bot

An asynchronous Telegram bot built with Python that fetches and formats song lyrics in real time using the Genius API.

## ✨ Features
- **Instant Lyrics Search:** Send a song title (and optionally the artist) to receive full lyrics directly in the chat.
- **Smart Message Splitting:** Automatically divides long lyrics into multiple messages to respect Telegram's 4,096-character limit without breaking lines mid-sentence.
- **Modular Architecture:** Clean separation between Telegram bot handlers, external API integration, and text utilities.
- **Unit Tested:** Includes automated tests with `pytest` and API mocking.

## 🛠️ Tech Stack
- **Python 3.10+**
- **[python-telegram-bot](https://github.com)** — Asynchronous Telegram Bot API wrapper.
- **[lyricsgenius](https://github.com)** — Python client for the Genius API.
- **[python-dotenv](https://github.com)** — Environment variable management.
- **[pytest](https://pytest.org)** — Unit testing framework.

## 📁 Project Structure
```text
lyrics-bot/
├── src/
│   ├── bot.py          # Main entry point and Telegram command/message handlers
│   ├── lyrics_api.py   # Genius API client wrapper
│   └── utils.py        # Text formatting and message chunking helpers
├── tests/
│   └── tests_api.py    # Automated unit tests
├── .env.example        # Template for required environment variables
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

## 🚀 Getting Started

### Prerequisites
1. A Telegram Bot Token from [@BotFather](https://t.me).
2. A Genius Client Access Token from the [Genius API Clients Portal](https://genius.com).

### Installation & Setup
1. **Navigate to the project directory:**
   ```bash
   cd lyrics-bot
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   Create a `.env` file based on `.env.example` and add your API keys:
   ```bash
   cp .env.example .env
   ```

5. **Run the bot:**
   ```bash
   python src/bot.py
   ```

## 🧪 Running Tests
Execute the test suite using `pytest`:
```bash
pytest -v
```
