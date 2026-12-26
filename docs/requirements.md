# System requirements
<!-- agent-hint
covers: the Spotify account, OAuth token, Connect device and spotifyd hook that playback needs, and what the tests cover
source: ovos_media_plugin_spotify/auth.py:main, ovos_media_plugin_spotify/spotify_client.py, ovos_media_plugin_spotify/spotifyd_hook.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: configuration.md
-->

This page tells you what you need before the plugin can start a track: an account, an OAuth token, and a Spotify Connect device.

## Example

```bash
ovos-spotify-oauth
```

The command asks for `YOUR CLIENT ID` and `YOUR CLIENT SECRET`. At the end it prints `ocp_spotify oauth token saved`.

## Steps

1. Get a Spotify Premium account. `ovos-spotify-autoconfigure` prints `SPOTIFY PREMIUM is required!`.
2. On developer.spotify.com, make an application. Add `https://127.0.0.1:8888` as a redirect URI.
3. Run `ovos-spotify-oauth` as the user that runs OpenVoiceOS. Type the client ID and the client secret.
4. Open the address that the command prints, and log in. Paste the address that the browser goes to. The browser can show a connection error at that address.
5. Start a Spotify Connect device on the same account: the Spotify app, a speaker, or spotifyd on the OVOS device.
6. Run `ovos-spotify-autoconfigure`. It lists the devices of the account and writes the config. See [Configuration](configuration.md).

## Reference

### What runs where

The plugin decodes no audio. It sends Web API calls to Spotify, and Spotify tells the Connect device to play. Thus the device must be online and must show in the device list of the account. When the device is not in the list, `supported_uris()` returns an empty list and logs a warning. `ovos-media` then does not select this backend.

### Token

The plugin stores the application and the token in the OAuth databases of `ovos-utils`, under the name `ocp_spotify`. When the token expires, the plugin refreshes it. The refresh needs `oauthlib`, which the plugin does not declare ([#90](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/90)). Install `oauthlib` in the same environment.

| Item | Value |
| :--- | :--- |
| Token name | `ocp_spotify` |
| Redirect URI | `https://127.0.0.1:8888` |
| OAuth scopes | `user-library-read streaming playlist-read-private user-top-read user-read-playback-state` |
| spotipy token cache | `$SPOTIFY_SKILL_CREDS_DIR/token`, default `~/.config/spotipy/token` |

### spotifyd and the event hook

To make the OVOS device itself a Connect device, run [spotifyd](https://github.com/Spotifyd/spotifyd). The console script `ovos-spotifyd-hook` tells the plugin about a pause, a resume, a track change and an end. The package installs it. spotifyd runs the hook on each player event. The hook reads the event from `PLAYER_EVENT` and sends one bus message.

Set the hook in the spotifyd configuration file. Use the full path of the console script when spotifyd does not run in the Python environment of OVOS:

```toml
[global]
on_song_change_hook = "/home/ovos/.venvs/ovos/bin/ovos-spotifyd-hook"
```

| `PLAYER_EVENT` | Bus message | Data keys |
| :--- | :--- | :--- |
| `start` | `spotifyd.start` | `position`, `track_id` |
| `play` | `spotifyd.play` | `position`, `duration`, `track_id` |
| `pause` | `spotifyd.pause` | `position`, `duration`, `track_id` |
| `load` | `spotifyd.load` | `position`, `track_id` |
| `volumeset` | `spotifyd.volume` | `volume` |
| `preloading` | `spotifyd.preloading` | `track_id` |
| `endoftrack` | `spotifyd.end_of_track` | `track_id` |
| `change` | `spotifyd.change` | `old_track_id`, `track_id` |
| `stop` | `spotifyd.stop` | `track_id` |

The plugin does not act on `spotifyd.volume` or `spotifyd.preloading`. `position` and `duration` are integers in milliseconds. For an event that is not in the table, the hook sends no message and opens no bus connection.

spotifyd 0.4 sends no `play` event and no `DURATION_MS`. With it, the plugin takes `spotifyd.change` as the confirmation of a start. The hook gives no track length, and a resume reports no `RESUMED` ([#85](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/85)).

Without the hook, the plugin only polls Spotify. [Known limits](limits.md) lists what you lose.

### Python dependencies

| Item | Value |
| :--- | :--- |
| Declared dependencies | `spotipy`, `ovos-config>=0.0.12,<4.0.0`, `ovos-plugin-manager>=3.2.4a2,<4.0.0`, `ovos-utils>=0.5.0,<1.0.0` |

## What the tests cover

The tests in `test/` use a mock `SpotifyClient` or patch its calls, and send `spotifyd.*` messages on a `FakeBus`. No test plays on a real device.

`test/test_conformance.py` runs the [MediaBackend conformance harness of ovoscope](https://github.com/OpenVoiceOS/ovoscope/blob/dev/docs/media-backend-conformance.md) on the backend with this mock.

---
[Home](index.md) · [Configuration →](configuration.md)
