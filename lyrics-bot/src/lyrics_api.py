import os
import lyricsgenius


class LyricsService:
    """Service responsible for fetching song lyrics from Genius API."""

    def __init__(self) -> None:
        token = os.getenv("GENIUS_ACCESS_TOKEN")
        if not token:
            raise ValueError("GENIUS_ACCESS_TOKEN is not set in environment variables.")

        self.genius = lyricsgenius.Genius(token, remove_section_headers=False)

    def get_lyrics(self, query: str) -> str | None:
        """Searches for a song and returns formatted title, artist, and lyrics."""
        song = self.genius.search_song(query)
        if not song:
            return None

        return f"🎵 *{song.title}* - {song.artist}\n\n{song.lyrics}"
