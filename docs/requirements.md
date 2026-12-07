# System requirements
<!-- agent-hint
covers: the Spotify account, OAuth token, Connect device and spotifyd hook that real playback needs, and what the tests cover
source: ovos_media_plugin_spotify/auth.py:main, ovos_media_plugin_spotify/spotify_client.py, ovos_media_plugin_spotify/spotifyd_hook.py, pyproject.toml
generated: no
verify: grep -q "REDIRECT_URI = 'https://127.0.0.1:8888'" ovos_media_plugin_spotify/auth.py && grep -q 'TOKEN_ID = "ocp_spotify"' ovos_media_plugin_spotify/auth.py && grep -q "SPOTIFY_SKILL_CREDS_DIR" ovos_media_plugin_spotify/auth.py && grep -q 'PLAYER_EVENT' ovos_media_plugin_spotify/spotifyd_hook.py && grep -q '^ovos-spotifyd-hook = "ovos_media_plugin_spotify.spotifyd_hook:main"' pyproject.toml && grep -q 'SPOTIFY PREMIUM is required' ovos_media_plugin_spotify/autoconfigure.py
see: configuration.md
-->

This page tells you what you need before the plugin can start a track: an account, an OAuth token, and a Spotify Connect device.

## Example

```bash
ovos-spotify-oauth
```

```text
YOUR CLIENT ID: <client id>
YOUR CLIENT SECRET: <client secret>
Go to the following URL: https://accounts.spotify.com/authorize?...
Enter the URL you were redirected to: https://127.0.0.1:8888/?code=...
ocp_spotify oauth token saved
```

## Steps

1. Get a Spotify Premium account. `ovos-spotify-autoconfigure` prints `SPOTIFY PREMIUM is required!`.
2. On developer.spotify.com, make an application. Add `https://127.0.0.1:8888` as a redirect URI.
3. Run `ovos-spotify-oauth`. Type the client ID and the client secret. Open the URL that it prints, log in, and paste the URL that the browser goes to. The command stores the token as `ocp_spotify` in the OAuth database of `ovos-utils`.
4. Start a Spotify Connect device on the same account: the Spotify app on a phone or a computer, a speaker, or spotifyd on the OVOS device.
5. Run `ovos-spotify-autoconfigure`. It lists the devices of the account and writes the config. See [Configuration](configuration.md).

## Reference

### What runs where

The plugin decodes no audio. It sends Web API calls (`start_playback`, `pause_playback`, `volume`) to Spotify, and Spotify tells the Connect device to play. Thus the device must be online and must show in the device list of the account. When the device is not in the list, `supported_uris()` returns an empty list and logs a warning, and ovos-media does not pick the backend.

### spotifyd and the event hook

To make the OVOS device itself a Connect device, run [spotifyd](https://github.com/Spotifyd/spotifyd). The plugin learns of pause, resume, a track change and an end only through bus messages `spotifyd.<event>`. The console script `ovos-spotifyd-hook` sends them. The package installs it. spotifyd runs the hook on each player event and passes the event in environment variables (`PLAYER_EVENT`, `TRACK_ID`, `POSITION_MS`, `VOLUME`). spotifyd 0.3.5 also passes `DURATION_MS` with the `play` and `pause` events. spotifyd 0.4.2 does not pass `DURATION_MS` and sends no `play` event ([#85](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/85)). The hook sends `position` and `duration` as integers in milliseconds. For an event that it does not know, the hook sends no message and opens no bus connection.

Set the hook in the spotifyd configuration file. Use the full path of the console script when spotifyd does not run in the Python environment of OVOS:

```toml
[global]
on_song_change_hook = "/home/ovos/.venvs/ovos/bin/ovos-spotifyd-hook"
```

The command line option is `--onevent`:

```bash
spotifyd --no-daemon --onevent /home/ovos/.venvs/ovos/bin/ovos-spotifyd-hook
```

Without the hook, the plugin finds the end of a track only by a poll of the device list every 2 seconds.

### Files and names

| Item | Value | Source |
| :--- | :--- | :--- |
| OAuth token name | `ocp_spotify` | `auth.py`, `spotify_client.py` |
| spotipy token cache | `$SPOTIFY_SKILL_CREDS_DIR/token`, default `~/.config/spotipy/token` | `auth.py` |
| OAuth scopes | `user-library-read streaming playlist-read-private user-top-read user-read-playback-state` | `auth.py` |
| Python dependencies | `spotipy`, `ovos-config`, `ovos-plugin-manager>=3.2.4a2,<4.0.0`, `ovos-utils` | `pyproject.toml` |
| URI scheme | `spotify` | `supported_uris()` |

## What the tests cover

The tests in `test/` replace `SpotifyClient` with a mock and send `spotifyd.*` messages on a `FakeBus`. No test calls the Spotify Web API or plays on a real device.

`test/test_conformance.py` runs the [MediaBackend conformance harness of ovoscope](https://github.com/OpenVoiceOS/ovoscope/blob/dev/docs/media-backend-conformance.md) on the backend with this mock.

---
[Home](index.md) · [Configuration →](configuration.md)
