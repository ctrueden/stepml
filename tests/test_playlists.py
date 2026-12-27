"""
Tests for course playlist generation.
"""

from stepml.generate_playlists import is_playable


def test_is_playable(tmp_path):
    song = tmp_path / "Song"
    assert not is_playable(song)
    song.mkdir()
    (song / "song.sm").touch()
    assert not is_playable(song)
    (song / "song.MP3").touch()
    assert is_playable(song)
