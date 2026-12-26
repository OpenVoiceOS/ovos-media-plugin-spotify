# ovos-media-plugin-spotify documentation
<!-- agent-hint
covers: the data flow, the setup commands and one line for each page
source: docs/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: ../README.md
-->

This plugin lets `ovos-media` and `ovos-audio` play `spotify:` uris on a Spotify Connect device.

```mermaid
flowchart LR
  M[ovos-media] -->|load_track, play, pause, stop| P[plugin]
  P -->|Spotify Web API| S[Spotify]
  S --> D[Connect device]
  D -.->|player events, spotifyd only| H[ovos-spotifyd-hook]
  H -->|spotifyd.* bus messages| P
  P -->|PlaybackEvent| M
```

## Quickstart

[Install the plugin](../README.md#install). Then run the two setup commands:

```bash
ovos-spotify-oauth
ovos-spotify-autoconfigure
```

The first command asks for the client ID and the client secret of your Spotify developer application. It stores an OAuth token. The second command finds your Spotify Connect devices and writes their config. Restart `ovos-media` after it.

## Pages

| Page | What you get there |
| :--- | :--- |
| [System requirements](requirements.md) | Account, OAuth, the Connect device, spotifyd and what the tests cover |
| [Configuration](configuration.md) | The entry points, each key that the plugin reads and each fixed value |
| [Playback events](events.md) | Which `PlaybackEvent` the plugin reports, and the cause of each one |
| [Legacy ovos-audio](legacy-audio.md) | The `mycroft.plugin.audioservice` entry point, its config and its limits |
| [Known limits](limits.md) | What does not work, with links to the open issues |

## Related pages in ovos-media

- [Playback backends](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/backends.md)
- [Backend events](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/backend-events.md)
- [Configuration reference](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/configuration.md)
- [Ecosystem](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/ecosystem.md)
