# Configuration
<!-- agent-hint
covers: every config key that the spotify plugin reads, with its default and the line that reads it, and what ovos-spotify-autoconfigure writes
source: ovos_media_plugin_spotify/__init__.py:SpotifyOCPAudioService.__init__, ovos_media_plugin_spotify/autoconfigure.py:main
generated: no
verify: grep -q 'self.device_name = self.config.get("identifier")' ovos_media_plugin_spotify/__init__.py && grep -q 'cfg\["media"\]\["audio_players"\]\["spotify-" + d\]' ovos_media_plugin_spotify/autoconfigure.py && grep -q '"aliases": \[d.replace("-", " ")\]' ovos_media_plugin_spotify/autoconfigure.py && grep -q 'self.DEFAULT_VOLUME = 90' ovos_media_plugin_spotify/spotify_client.py && python3 -c "import json,re; [json.loads(b) for b in re.findall(r'\x60\x60\x60json\n(.*?)\x60\x60\x60', open('docs/configuration.md').read(), re.S)]"
see: events.md
-->

This page lists every key that the plugin reads from its config entry, and shows the config that `ovos-spotify-autoconfigure` writes.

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

To make this device the first choice for audio, add `"preferred_audio_services": ["spotify-OVOS-Kitchen"]` to the `media` block. ovos-media matches the name of a backend (the entry key) or one of its `aliases`, so `"OVOS Kitchen"` works too.

## Steps

1. Run `ovos-spotify-autoconfigure` after `ovos-spotify-oauth`. It writes `~/.config/mycroft/mycroft.conf`.
2. When the account has more than one device, the command asks for a default. It writes an `audio_players` entry for each device, and an `Audio.backends` entry only for the default device.
3. Restart ovos-media. It reads the `audio_players` entries once at start-up.

The backend is a `RemoteAudioPlayerBackend`. ovos-media never loads a remote backend by itself, so the `audio_players` entry is necessary. The ovos-media [Configuration reference](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/configuration.md) describes the `media` block in full.

## Reference

### Entry-point names

| Group | Name | Object |
| :--- | :--- | :--- |
| `opm.media.audio` | `ovos-media-audio-plugin-spotify` | `SpotifyOCPAudioService` |
| `mycroft.plugin.audioservice` | `ovos_spotify` | module `ovos_media_plugin_spotify.audio`, see [Legacy ovos-audio](legacy-audio.md) |
| console script | `ovos-spotify-oauth` | `ovos_media_plugin_spotify.auth:main` |
| console script | `ovos-spotify-autoconfigure` | `ovos_media_plugin_spotify.autoconfigure:main` |

### Plugin keys

| Key | Default | Effect | Read at |
| :--- | :--- | :--- | :--- |
| `identifier` | none | The device name, as Spotify lists it. The plugin plays on the device with this exact name. | `SpotifyOCPAudioService.__init__`: `self.config.get("identifier")` |

The plugin reads no other key. These values are fixed in the code:

| Value | Fixed at | Where |
| :--- | :--- | :--- |
| Normal volume | `90` | `SpotifyClient.DEFAULT_VOLUME` |
| Ducked volume | `30` (`90 / 3`) | `lower_volume()` |
| Device poll interval | 2 seconds | `poll_interval` |
| Device list cache | 60 seconds | `SpotifyClient.devices` |

---
[← System requirements](requirements.md) · [Home](index.md) · [Playback events →](events.md)
