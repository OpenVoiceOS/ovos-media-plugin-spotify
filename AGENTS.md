# AGENTS.md

## Purpose

Spotify Connect plugin. It starts playback on a Spotify Connect device through the Spotify Web API (`spotipy`). It supplies a remote audio backend for ovos-media (MediaBackend v2, `opm.media.audio`), an audio service for the legacy ovos-audio (`mycroft.plugin.audioservice`), and two setup commands.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_media_plugin_spotify/__init__.py` | `SpotifyOCPAudioService` (ovos-media backend) |
| `ovos_media_plugin_spotify/audio.py` | Legacy `SpotifyAudioService` and `load_service` |
| `ovos_media_plugin_spotify/spotify_client.py` | `SpotifyClient`, the Web API wrapper, and the OAuth refresh |
| `ovos_media_plugin_spotify/spotifyd.py` | `SpotifydHooks` (legacy) and `SpotifydEvents` (v2): listeners for `spotifyd.*` bus messages |
| `ovos_media_plugin_spotify/auth.py` | `ovos-spotify-oauth` |
| `ovos_media_plugin_spotify/autoconfigure.py` | `ovos-spotify-autoconfigure` |
| `ovos_media_plugin_spotify/spotifyd_hook.py` | `ovos-spotifyd-hook`: the spotifyd event hook that sends `spotifyd.*` messages |
| `test/` | Unit tests with a mock `SpotifyClient` and a `FakeBus` |
| `docs/` | User docs, start at `docs/index.md` |

## Setup and test

```bash
uv venv && uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/pytest test/
```

## Rules

- Never edit `version.py`.
- The ovos-media backend reports playback only through `self.report` and `self.report_track_end`. It sends no playback state on the bus.
- `pause()` and `resume()` only ask Spotify. The `spotifyd.*` listeners report `PAUSED` and `RESUMED`.
- `stop()` belongs to the base class. Implement `_stop()`.
- Docs follow `docs/index.md`. A change to a config key or an event updates `docs/configuration.md` or `docs/events.md` in the same PR.
