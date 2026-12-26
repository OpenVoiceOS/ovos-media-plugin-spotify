# AGENTS.md

## Purpose

Spotify Connect plugin. It starts playback on a Spotify Connect device through the Spotify Web API (`spotipy`). It supplies a remote audio backend for ovos-media (MediaBackend v2, `opm.media.audio`), an audio service for the legacy ovos-audio (`mycroft.plugin.audioservice`), and three console scripts.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_media_plugin_spotify/__init__.py` | `SpotifyOCPAudioService`, the ovos-media backend |
| `ovos_media_plugin_spotify/audio.py` | Legacy `SpotifyAudioService` and `load_service` |
| `ovos_media_plugin_spotify/spotify_client.py` | `SpotifyClient`, the Web API wrapper, and the OAuth refresh |
| `ovos_media_plugin_spotify/spotifyd.py` | `SpotifydHooks` (legacy) and `SpotifydEvents` (v2): listeners for `spotifyd.*` messages |
| `ovos_media_plugin_spotify/auth.py` | `ovos-spotify-oauth` |
| `ovos_media_plugin_spotify/autoconfigure.py` | `ovos-spotify-autoconfigure` |
| `ovos_media_plugin_spotify/spotifyd_hook.py` | `ovos-spotifyd-hook`: the spotifyd event hook that sends `spotifyd.*` messages |
| `test/` | Unit tests with a mock `SpotifyClient` and a `FakeBus` |
| `docs/` | User docs, start at `docs/index.md` |

## Setup, test, lint

```bash
uv venv && uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/pytest test/ -v                       # .github/workflows/build-tests.yml
ruff check . --exclude _gh_automations          # .github/workflows/lint.yml
python3 docs/check_examples.py                  # docs tables against the source
```

`opm-check.yml`, `license_check.yml` and `repo-health.yml` also run on a pull request.

## Rules

- Never edit `version.py`.
- `auth.py` and `spotify_client.py` use the same redirect URI, on `127.0.0.1`. `test/test_oauth_redirect_uri.py` enforces this.
- The README must not contain `localhost`, which Spotify rejects. The same test checks it.
- The ovos-media backend reports playback only through `self.report` and `self.report_track_end`. It sends no playback state on the bus (`test/test_lifecycle.py`).
- The strict `xfail` marks in `test/test_conformance.py` name open issues. A fix removes its mark.
- `stop()` belongs to the base class. Implement `_stop()`.
- A change to a key, an entry point, a hook event, a fixed value or a dependency updates the table in `docs/`.
