# ovos-media-plugin-spotify
<!-- agent-hint
covers: what the plugin does, install, the smallest working config, links into docs/
source: pyproject.toml, ovos_media_plugin_spotify/__init__.py, ovos_media_plugin_spotify/autoconfigure.py
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) plugin plays `spotify:` uris on a Spotify Connect device. It sends its commands through the Spotify Web API (`spotipy`). The Connect device plays the audio, not the plugin. [ovos-media](https://github.com/OpenVoiceOS/ovos-media) loads it as a remote audio backend. The legacy `ovos-audio` service loads it as an audio service.

The plugin does not search Spotify. The companion plugin [ovos-media-provider-spotify](https://github.com/OpenVoiceOS/ovos-media-provider-spotify) does the search.

## Install

Install the plugin in the environment that runs `ovos-media` or `ovos-audio`. The plugin installs neither of them.

```bash
uv pip install --prerelease=allow ovos-media-plugin-spotify
```

`--prerelease=allow` is necessary: release 0.2.7 has no `ovos-spotifyd-hook` command. The releases with this command are prereleases. The plugin also needs `ovos-plugin-manager>=3.2.4a2`, which is a prerelease.

The token refresh needs `oauthlib`, and the plugin does not declare it ([#90](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/90)). Install it in the same environment:

```bash
uv pip install oauthlib
```

Playback needs these items:

- A Spotify Premium account.
- A Spotify developer application with the redirect URI `https://127.0.0.1:8888`.
- A Spotify Connect device that is online on the same account.
- Internet access.

Then store a token and write the config:

```bash
ovos-spotify-oauth
ovos-spotify-autoconfigure
```

Restart `ovos-media`. [System requirements](docs/requirements.md) gives each step.

## Configuration

`ovos-spotify-autoconfigure` writes one entry for each device to `~/.config/mycroft/mycroft.conf`. This is the smallest entry for `ovos-media`. `MyDevice` is the device name that Spotify shows.

```json
{
  "media": {
    "audio_players": {
      "spotify-MyDevice": {
        "module": "ovos-media-audio-plugin-spotify",
        "identifier": "MyDevice"
      }
    }
  }
}
```

| Key | Default | Effect |
| :--- | :--- | :--- |
| `identifier` | none | The plugin plays on the device with this exact name. |

The backend is remote, so `ovos-media` loads it only from an `audio_players` entry. [Configuration](docs/configuration.md) lists the other keys of the entry.

## Documentation

The [documentation index](docs/index.md) gives the reading order.

| Page | What you get there |
| :--- | :--- |
| [System requirements](docs/requirements.md) | Account, OAuth, the Connect device and spotifyd |
| [Configuration](docs/configuration.md) | The config that the plugin reads, with each default |
| [Playback events](docs/events.md) | Which `PlaybackEvent` the plugin reports, and when |
| [Legacy ovos-audio](docs/legacy-audio.md) | The `mycroft.plugin.audioservice` entry point and its limits |
| [Known limits](docs/limits.md) | What does not work, with links to the open issues |
| [Media plugins, OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/media-plugins/) | How this plugin compares with the other playback backends |

## License

Apache-2.0. See [LICENSE](LICENSE).
