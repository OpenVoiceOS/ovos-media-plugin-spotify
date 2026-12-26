# Known limits
<!-- agent-hint
covers: the known limits of the ovos-media backend, each with its open issue or its code location
source: ovos_media_plugin_spotify/__init__.py, ovos_media_plugin_spotify/spotify_client.py, ovos_media_plugin_spotify/spotifyd.py, gh issue list -R OpenVoiceOS/ovos-media-plugin-spotify
generated: no
verify: python3 docs/check_examples.py
see: index.md
-->

This page lists the limits of the plugin that a user can meet. Each row names the open issue or the code. [Legacy ovos-audio](legacy-audio.md#limits) has its own list.

## Example

```bash
gh issue list -R OpenVoiceOS/ovos-media-plugin-spotify --state open
```

This command prints the open issues of the repository.

## Uris

| Limit | Where |
| :--- | :--- |
| A `spotify:playlist:` uri does not play, and the plugin reports `ERROR`. The plugin reads the reply object of `playlist_tracks` as a list of tracks. | `SpotifyClient.play`, `tracks_from_playlist` |
| A `spotify:artist:` uri plays the top tracks of the artist. | `SpotifyClient.tracks_from_artist` |
| A `spotify:album:` uri plays only the first page of tracks that `album_tracks` returns. | `SpotifyClient.tracks_from_album` |
| With the spotifyd hook, the events of an artist or album uri name the track uris. `ovos-media` drops the end, so the queue does not advance. | [#83](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/83) |

## Control

| Limit | Where |
| :--- | :--- |
| No seek. | `can_seek = False` |
| No hard stop: `stop()` pauses the device, because the Web API has no stop. | `SpotifyOCPAudioService._stop` |
| `lower_volume()` and `restore_volume()` raise while a track plays, so the volume does not go down. | [#62](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/62) |
| `resume()` does nothing until a `spotifyd.pause` message arrives. A device with no hook does not resume. | [#70](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/70) |
| An expired token cannot be refreshed without `oauthlib`, which the plugin does not declare. Install `oauthlib`. | [#90](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/90) |

## Events

| Limit | Where |
| :--- | :--- |
| With spotifyd 0.4, the hook gives no track length, and the plugin reports no `RESUMED`. `spotifyd.change` still confirms a start. | [#85](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/85) |
| A late spotifyd message after `stop()` reports `PAUSED` for the stopped track. `ovos-media` ignores this report. | [#65](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/65) |
| A late `spotifyd.end_of_track` reports the end with the uri of the next track. | [#68](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/68) |
| After `stop()` of a track that plays, a resume from the Spotify app reports no `TRACK_START`. | [#79](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/79) |

## Without the spotifyd hook

| Limit | Where |
| :--- | :--- |
| The plugin reports no `PAUSED` and no `RESUMED`. | `SpotifydEvents` |
| The plugin reports the end of a track only when the device list shows the device as not active. | `_wait_until_finished` |
| The poll can report `ERROR` for a track that plays. This occurs when the device becomes active after the first poll, because the plugin keeps the device list for 60 seconds. | `_wait_until_finished`, `SpotifyClient.devices` |
| A device that starts after `stop()` is not seen, so the plugin reports nothing for it. | `_wait_until_finished` |

## Devices

| Limit | Where |
| :--- | :--- |
| A device that comes online can take up to 60 seconds to show. The plugin keeps a list that is not empty for that time. | `SpotifyClient.devices` |
| `supported_uris()` can make a network request, and it does so on each call while the list is empty. | [#91](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/91) |
| A device that confirms no start in 30 seconds gives `ERROR`. The device gets no stop request. | `_wait_until_finished` |
| Playback needs a Spotify Premium account and a Connect device. | [System requirements](requirements.md) |

---
[← Legacy ovos-audio](legacy-audio.md) · [Home](index.md)
