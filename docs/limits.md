# Known limits
<!-- agent-hint
covers: the known limits of the spotify plugin, each with its open issue or its code line
source: ovos_media_plugin_spotify/__init__.py, ovos_media_plugin_spotify/spotify_client.py, gh issue list -R OpenVoiceOS/ovos-media-plugin-spotify
generated: no
verify: grep -q 'can_seek = False' ovos_media_plugin_spotify/__init__.py && grep -q 'self.spotify.volume(int(self.spotify.DEFAULT_VOLUME / 3))' ovos_media_plugin_spotify/__init__.py && grep -q 'raise NoSpotifyDevicesError' ovos_media_plugin_spotify/spotify_client.py
see: index.md
-->

This page lists the limits of the plugin that a user can meet. The table names the open issue or the code line for each limit.

## Example

```bash
gh issue list -R OpenVoiceOS/ovos-media-plugin-spotify --state open
```

This command prints the open issues of the repository.

## Limits

| Limit | Where |
| :--- | :--- |
| No seek. | `can_seek = False` |
| No hard stop: `stop()` pauses the device, because the Web API has no stop. | `SpotifyOCPAudioService._stop` |
| Volume ducking calls `SpotifyClient.volume()` with no device id. `validate_device_id(None)` raises `NoSpotifyDevicesError`, so `lower_volume()` and `restore_volume()` raise while a track plays. | `SpotifyOCPAudioService.lower_volume` |
| With spotifyd 0.4, the hook confirms no start and gives no track length, because spotifyd 0.4 sends no `play` event and no `DURATION_MS` ([#85](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/85)). | `ovos_media_plugin_spotify/spotifyd_hook.py` |
| The plugin caches the device list for 60 seconds. A device that comes online can take up to 60 seconds to show. | `SpotifyClient.devices` |
| Without the spotifyd hook, the plugin finds the end of a track only by the device poll, and it does not report `PAUSED` or `RESUMED`. | `_wait_until_finished` |
| Without the spotifyd hook, the poll reports `TRACK_START`. After `start_playback`, the next read of the device list gets a new list. When the device is active at the first poll (`poll_interval` seconds, 2 by default, after `play()`), that poll reports `TRACK_START`. When the device becomes active after the first poll, the cached list shows it as not active for up to 60 seconds. That is longer than `start_timeout`, so the plugin can report `ERROR` for a track that plays. While the start is awaited, the poll does not look for the end of the track. | `_wait_until_finished`, `SpotifyClient.play` |
| A device that confirms no start in `start_timeout` seconds (30 by default) gives `ERROR`. The device gets no stop request then. | `_wait_until_finished` |
| Without the spotifyd hook, a device that starts after `stop()` is not seen, so the plugin reports nothing for it. | `_wait_until_finished` |
| Real playback needs a Spotify Premium account and a Connect device. The tests use a mock `SpotifyClient`. | [System requirements](requirements.md) |

---
[← Legacy ovos-audio](legacy-audio.md) · [Home](index.md)
