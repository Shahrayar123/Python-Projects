import os
import sys
from unittest.mock import MagicMock, patch
import pytest

# Add src directory to Python path so imports work properly
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from lyrics_api import LyricsService
from utils import split_message


def test_split_message_short_text():
    """Tests that short messages are not split."""
    text = "Short song lyrics."
    result = split_message(text, max_length=100)
    assert result == [text]


def test_split_message_long_text():
    """Tests that long messages are split cleanly across lines."""
    line = "A" * 40
    text = f"{line}\n{line}\n{line}"
    result = split_message(text, max_length=90)
    assert len(result) == 2
    assert result[0] == f"{line}\n{line}"
    assert result[1] == line


def test_lyrics_service_missing_token(monkeypatch):
    """Tests that initializing LyricsService without a token raises ValueError."""
    monkeypatch.delenv("GENIUS_ACCESS_TOKEN", raising=False)
    with pytest.raises(ValueError, match="GENIUS_ACCESS_TOKEN is not set"):
        LyricsService()


@patch("lyrics_api.lyricsgenius.Genius")
def test_get_lyrics_success(mock_genius_class, monkeypatch):
    """Tests successful retrieval and formatting of song lyrics."""
    monkeypatch.setenv("GENIUS_ACCESS_TOKEN", "fake_token")

    mock_song = MagicMock()
    mock_song.title = "Yellow"
    mock_song.artist = "Coldplay"
    mock_song.lyrics = "Look at the stars..."

    mock_genius_instance = MagicMock()
    mock_genius_instance.search_song.return_value = mock_song
    mock_genius_class.return_value = mock_genius_instance

    service = LyricsService()
    result = service.get_lyrics("Yellow Coldplay")

    assert result == "🎵 *Yellow* - Coldplay\n\nLook at the stars..."
    mock_genius_instance.search_song.assert_called_once_with("Yellow Coldplay")


@patch("lyrics_api.lyricsgenius.Genius")
def test_get_lyrics_not_found(mock_genius_class, monkeypatch):
    """Tests behavior when no song matches the search query."""
    monkeypatch.setenv("GENIUS_ACCESS_TOKEN", "fake_token")

    mock_genius_instance = MagicMock()
    mock_genius_instance.search_song.return_value = None
    mock_genius_class.return_value = mock_genius_instance

    service = LyricsService()
    result = service.get_lyrics("NonExistentSong12345")

    assert result is None
