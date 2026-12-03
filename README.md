# ovos-media-plugin-spotify
<!-- agent-hint
covers: what the plugin does, install, the smallest working config, links into docs/
source: pyproject.toml, ovos_media_plugin_spotify/__init__.py
generated: no
verify: grep -q '^ovos-media-audio-plugin-spotify = ' pyproject.toml && grep -q '^ovos-spotify-oauth = ' pyproject.toml && grep -q '"module": "ovos-media-audio-plugin-spotify"' README.md && grep -q 'self.config.get("identifier")' ovos_media_plugin_spotify/__init__.py && python3 -c "import json,re; [json.loads(b) for b in re.findall(r'\x60\x60\x60json\n(.*?)\x60\x60\x60', open('README.md').read(), re.S)]"
see: docs/index.md
-->

This plugin starts Spotify playback on a Spotify Connect device through the Spotify Web API (`spotipy`). The device plays the audio, not the plugin. [ovos-media](https://github.com/OpenVoiceOS/ovos-media) loads it as a remote audio backend. The legacy `ovos-audio` service loads it as an audio service. For voice search, use the companion skill [skill-ovos-spotify](https://github.com/OpenVoiceOS/skill-ovos-spotify).

## Install

```bash
uv pip install --prerelease=allow ovos-media-plugin-spotify
ovos-spotify-oauth
ovos-spotify-autoconfigure
```

Real playback needs a Spotify Premium account, a Spotify developer application and a Spotify Connect device that is online. See [System requirements](docs/requirements.md).

## Smallest config

`ovos-spotify-autoconfigure` writes an entry like this one to `~/.config/mycroft/mycroft.conf`. `MyDevice` is the device name that Spotify shows.

```json
{
  "media": {
    "preferred_audio_services": ["spotify-MyDevice"],
    "audio_players": {
      "spotify-MyDevice": {
        "module": "ovos-media-audio-plugin-spotify",
        "identifier": "MyDevice"
      }
    }
  }
}
```

The backend is remote, so ovos-media loads it only from an `audio_players` entry. The name in `preferred_audio_services` is the key of that entry.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Index](docs/index.md) | The reading order of all pages |
| [System requirements](docs/requirements.md) | Account, OAuth, the Connect device and spotifyd |
| [Configuration](docs/configuration.md) | Every key that the plugin reads, with its default |
| [Playback events](docs/events.md) | Which `PlaybackEvent` the plugin reports, and when |
| [Legacy ovos-audio](docs/legacy-audio.md) | The `mycroft.plugin.audioservice` entry point |
| [Known limits](docs/limits.md) | Limits, with links to the open issues |

## License

Apache-2.0. See [LICENSE](LICENSE).
