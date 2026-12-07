# Legacy ovos-audio
<!-- agent-hint
covers: the mycroft.plugin.audioservice entry point, its config and how it reports playback to ovos-audio
source: pyproject.toml, ovos_media_plugin_spotify/audio.py:load_service, ovos_media_plugin_spotify/audio.py:SpotifyAudioService
generated: no
verify: grep -q '^ovos_spotify = "ovos_media_plugin_spotify.audio"' pyproject.toml && grep -q "in \['spotify', 'ovos_spotify'\]" ovos_media_plugin_spotify/audio.py && grep -q "backends\[b\].get('active', True)" ovos_media_plugin_spotify/audio.py && python3 -c "import json,re; [json.loads(b) for b in re.findall(r'\x60\x60\x60json\n(.*?)\x60\x60\x60', open('docs/legacy-audio.md').read(), re.S)]"
see: limits.md
-->

This page tells you how to use the plugin with the legacy `ovos-audio` service instead of ovos-media.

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

1. Install the plugin in the environment of `ovos-audio`, and run `ovos-spotify-oauth`.
2. Add a backend entry with `"type": "ovos_spotify"` (or `"spotify"`) and the device name in `identifier`. `ovos-spotify-autoconfigure` writes this entry for the default device.
3. Restart ovos-audio.

## Reference

| Item | Value |
| :--- | :--- |
| Entry-point group | `mycroft.plugin.audioservice` |
| Entry-point name | `ovos_spotify`, which points to the module `ovos_media_plugin_spotify.audio` |
| Loader | `load_service(base_config, bus)` makes one `SpotifyAudioService` for each matching entry in `backends` |
| Accepted `type` values | `spotify`, `ovos_spotify` |
| `active` default | `true` |
| Keys | `identifier`, the device name |

When no entry matches, `load_service` logs `No Spotify backends have been configured` and returns no service.

The legacy class does not use `PlaybackEvent`. It listens to the same `spotifyd.*` messages through `SpotifydHooks`, which also sends `ovos.common_play.player.state` and `ovos.common_play.media.state` messages on the bus. It calls the `AudioBackend` callbacks of `ovos-plugin-manager`:

| What happens | Call |
| :--- | :--- |
| `play()`, or `spotifyd.play` | `_track_start_callback(uri)` |
| `spotifyd.end_of_track`, `stop()`, or the poll finds the device not active | `_track_start_callback(None)` |

`play()` in the legacy class blocks until the track ends: the poll finds the device not active, or `stop()` or `spotifyd.end_of_track` ends the track.

---
[← Playback events](events.md) · [Home](index.md) · [Known limits →](limits.md)
