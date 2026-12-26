# Legacy ovos-audio
<!-- agent-hint
covers: the mycroft.plugin.audioservice entry point, its config, how it reports playback to ovos-audio and its limits
source: pyproject.toml, ovos_media_plugin_spotify/audio.py:load_service, ovos_media_plugin_spotify/audio.py:SpotifyAudioService
generated: no
verify: python3 docs/check_examples.py
see: limits.md
-->

This page tells you how to use the plugin with the legacy `ovos-audio` service, and what does not work there.

## Example

```json
{
  "Audio": {
    "backends": {
      "spotify": {"type": "ovos_spotify", "identifier": "OVOS-Kitchen", "active": true}
    }
  }
}
```

## Steps

1. Use a prerelease of `ovos-audio`. Release 1.2.0 requires `ovos-plugin-manager` below 3.0, so it cannot run with this plugin.
2. [Install the plugin](../README.md#install) in the environment of `ovos-audio`, and run `ovos-spotify-oauth`.
3. Add a backend entry with `"type": "ovos_spotify"` and the device name in `identifier`. `ovos-spotify-autoconfigure` writes this entry for the default device.
4. Restart `ovos-audio`.

## Reference

| Item | Value |
| :--- | :--- |
| Entry-point group | `mycroft.plugin.audioservice` |
| Entry-point name | `ovos_spotify` |
| Accepted `type` values | `spotify`, `ovos_spotify` |
| `active` default | `true` |
| Plugin key | `identifier` |

`load_service(base_config, bus)` makes one `SpotifyAudioService` for each matching entry in `backends`. When no entry matches, it logs `No Spotify backends have been configured` and returns no service.

The legacy class does not use `PlaybackEvent`. It listens to the `spotifyd.*` messages through `SpotifydHooks`, which also sends `ovos.common_play.player.state` and `ovos.common_play.media.state` messages. It calls the track start callback of `ovos-audio`:

| What happens | Call |
| :--- | :--- |
| `play()` or `spotifyd.play` | `_track_start_callback(uri)` |
| `spotifyd.end_of_track`, `stop()`, or the poll finds the device not active | `_track_start_callback(None)` |

## Limits

These limits come from `ovos_media_plugin_spotify/audio.py`.

| Limit | Cause |
| :--- | :--- |
| A stop request waits until the track ends. | `play()` blocks while the track plays, and `ovos-audio` holds its service lock during `play()`. The stop handler needs the same lock. |
| `pause()` does nothing, so `resume()` does nothing too. | `pause()` gives the device name to `is_playing()`, which looks for a device id. |
| The volume does not go down while OpenVoiceOS listens or speaks. | `lower_volume()` uses the same `is_playing()` call. |
| A `spotify:playlist:` uri does not play. | `play()` calls `SpotifyClient.play`, as the `ovos-media` backend does. |

The `ovos-media` backend has its own list in [Known limits](limits.md).

---
[← Playback events](events.md) · [Home](index.md) · [Known limits →](limits.md)
