# Configuration
<!-- agent-hint
covers: the entry points, the config that ovos-spotify-autoconfigure writes, each key that the plugin reads and each fixed value
source: pyproject.toml, ovos_media_plugin_spotify/__init__.py:SpotifyOCPAudioService, ovos_media_plugin_spotify/autoconfigure.py:main, ovos_media_plugin_spotify/spotify_client.py:SpotifyClient
generated: no
verify: python3 docs/check_examples.py
see: events.md
-->

This page lists the keys that the plugin reads from its config entry, and shows the config that `ovos-spotify-autoconfigure` writes.

## Example

For a device that Spotify lists as `OVOS-Kitchen`, `ovos-spotify-autoconfigure` writes these entries:

```json
{
  "media": {
    "audio_players": {
      "spotify-OVOS-Kitchen": {
        "module": "ovos-media-audio-plugin-spotify",
        "identifier": "OVOS-Kitchen",
        "aliases": ["OVOS Kitchen"],
        "active": true
      }
    }
  },
  "Audio": {
    "backends": {
      "spotify-OVOS-Kitchen": {
        "type": "ovos_spotify",
        "identifier": "OVOS-Kitchen",
        "active": true
      }
    }
  }
}
```

The command does not set a preferred backend. To make this device the first choice, add `"preferred_audio_services": ["spotify-OVOS-Kitchen"]` to the `media` block. `ovos-media` matches the entry key or one of its `aliases`, so `"OVOS Kitchen"` also matches.

## Steps

1. Run `ovos-spotify-autoconfigure` after `ovos-spotify-oauth`.
2. When the account has more than one device, select the default device. The command writes an `audio_players` entry for each device. It writes an `Audio.backends` entry only for the default device.
3. Restart `ovos-media`. It reads the `audio_players` entries at start-up.

The backend is a `RemoteAudioPlayerBackend`. `ovos-media` does not load a remote backend by itself, so the `audio_players` entry is necessary. The [configuration reference of ovos-media](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/configuration.md) describes the `media` block.

## Reference

### Entry points and commands

| Group | Name | Object |
| :--- | :--- | :--- |
| `opm.media.audio` | `ovos-media-audio-plugin-spotify` | `ovos_media_plugin_spotify:SpotifyOCPAudioService` |
| `mycroft.plugin.audioservice` | `ovos_spotify` | `ovos_media_plugin_spotify.audio` |
| `console_scripts` | `ovos-spotify-oauth` | `ovos_media_plugin_spotify.auth:main` |
| `console_scripts` | `ovos-spotify-autoconfigure` | `ovos_media_plugin_spotify.autoconfigure:main` |
| `console_scripts` | `ovos-spotifyd-hook` | `ovos_media_plugin_spotify.spotifyd_hook:main` |

### Plugin keys

| Key | Default | Effect |
| :--- | :--- | :--- |
| `identifier` | none | The device name, as Spotify lists it. The plugin plays on the device with this exact name. |

The plugin reads no other key.

### Keys that ovos-media reads

| Key | Default | Effect |
| :--- | :--- | :--- |
| `module` | none | The entry-point name of the backend. It is necessary. |
| `active` | `true` | With `false`, `ovos-media` does not load the entry. |
| `aliases` | the key of the entry, the entry-point name and `spotify` | Other names for this entry. A value here replaces the default names. An empty list keeps the defaults. |

### Fixed values

| Value | Number | Where |
| :--- | :--- | :--- |
| Normal volume | 90 | `SpotifyClient.DEFAULT_VOLUME` |
| Ducked volume | 30 | `lower_volume()` |
| Device poll interval, seconds | 2 | `SpotifyOCPAudioService.poll_interval` |
| Start timeout, seconds | 30 | `SpotifyOCPAudioService.start_timeout` |
| Device list cache, seconds | 60 | `SpotifyClient.devices` |

The volume calls of `lower_volume()` and `restore_volume()` raise while the device plays ([#62](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/62)).

---
[← System requirements](requirements.md) · [Home](index.md) · [Playback events →](events.md)
