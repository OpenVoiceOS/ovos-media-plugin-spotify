# ovos-media-plugin-spotify documentation
<!-- agent-hint
covers: the reading order of the docs and one line for each page
source: docs/
generated: no
verify: diff <(ls docs/*.md | grep -v index.md | xargs -n1 basename | sort) <(grep -o '([a-z0-9-]*\.md)' docs/index.md | tr -d '()' | sort -u)
see: ../README.md
-->

This plugin lets ovos-media and ovos-audio play `spotify:` URIs on a Spotify Connect device.

The plugin supplies 2 backends: `ovos-media-audio-plugin-spotify` for ovos-media and the legacy `ovos_spotify` for ovos-audio. It also installs 2 commands: `ovos-spotify-oauth` and `ovos-spotify-autoconfigure`.

## Quickstart

```bash
uv pip install --prerelease=allow ovos-media-plugin-spotify
ovos-spotify-oauth
ovos-spotify-autoconfigure
```

The first command asks for the client ID and the client secret of your Spotify developer application, and stores an OAuth token. The second command finds your Spotify Connect devices and writes one `audio_players` entry for each device. Restart ovos-media after it.

## Pages

| Page | What you get there |
| :--- | :--- |
| [System requirements](requirements.md) | Account, OAuth, the Connect device, spotifyd and what the tests cover |
| [Configuration](configuration.md) | Every key that the plugin reads, with its default and the line that reads it |
| [Playback events](events.md) | Which `PlaybackEvent` the plugin reports, and the cause of each one |
| [Legacy ovos-audio](legacy-audio.md) | The `mycroft.plugin.audioservice` entry point and its config |
| [Known limits](limits.md) | Limits, with links to the open issues |

## Related pages in ovos-media

- [Playback backends](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/backends.md)
- [Backend events](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/backend-events.md)
- [Configuration reference](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/configuration.md)
- [Ecosystem](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/ecosystem.md)
