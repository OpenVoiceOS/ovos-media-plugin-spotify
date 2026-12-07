# Playback events
<!-- agent-hint
covers: which PlaybackEvent the spotify backend reports, and the cause of each one
source: ovos_media_plugin_spotify/__init__.py:SpotifyOCPAudioService, ovos_media_plugin_spotify/spotifyd.py:SpotifydEvents
generated: no
verify: f=ovos_media_plugin_spotify/__init__.py; grep -q 'self.report(PlaybackEvent.TRACK_START, uri=self._now_playing)' $f && grep -q 'def _take_awaited' $f && grep -q 'self.report(PlaybackEvent.PAUSED' $f && grep -q 'self.report(PlaybackEvent.RESUMED' $f && grep -q 'error="spotify playback error"' $f && ! grep -q 'PlaybackEvent.STOPPED' $f && grep -q 'is_resume = new_uri == self.current_uri' ovos_media_plugin_spotify/spotifyd.py
see: legacy-audio.md
-->

This page tells you which `PlaybackEvent` the ovos-media backend of this plugin reports, and what causes each one. The legacy `ovos_spotify` service uses other callbacks; see [Legacy ovos-audio](legacy-audio.md).

## Example

A track that plays to its end on a spotifyd device gives this sequence:

```text
load_track(uri)        -> stores the uri, returns True, reports nothing
play()                 -> the Web API call start_playback, reports nothing
                          starts a thread that polls the device every 2 s
spotifyd.play          -> TRACK_START(uri), the first confirmation of the start
                          (the poll reports it instead when it sees the
                          device playing before the message arrives)
spotifyd.play          -> same track id: nothing more
spotifyd.end_of_track  -> END_OF_MEDIA(uri)
```

A track that a user pauses in the Spotify app gives `PAUSED` on `spotifyd.pause`, and `RESUMED` on the next `spotifyd.play` with the same track id.

## How the plugin reports

The backend is a remote backend: the Connect device plays the audio. The plugin never sends playback state on the message bus. It calls `self.report(...)` or `self.report_track_end(...)` from `ovos-plugin-manager`. `pause()` and `resume()` only ask Spotify. They report nothing. The `spotifyd.*` messages report `PAUSED` and `RESUMED`, for a pause from OVOS and for a pause from the Spotify app. The ovos-media page [Backend events](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/backend-events.md) tells what the daemon does with each event.

## Reference

| Event | Cause | Code |
| :--- | :--- | :--- |
| `TRACK_START` | `spotifyd.play` for the track that `play()` asked for, while the start is awaited | `on_track_resume`, `on_track_start` |
| `TRACK_START` | The poll finds the device playing, while the start is awaited | `_wait_until_finished`, `on_track_start` |
| `TRACK_START` | `spotifyd.play` with a track id that differs from the last one | `SpotifydEvents.on_spotify_play` |
| `TRACK_START` | `spotifyd.change`: a track started outside of OVOS, for example a skip in the Spotify app | `SpotifydEvents.on_spotify_change` |
| `PAUSED` | `spotifyd.pause`, when the plugin is not paused | `on_track_pause` |
| `RESUMED` | `spotifyd.play` with the same track id, when the plugin is paused and no start is awaited | `on_track_resume` |
| `END_OF_MEDIA` | `spotifyd.end_of_track` | `on_track_end` |
| `END_OF_MEDIA` | `spotifyd.stop`, for example when playback moves to another device | `on_track_end` |
| `END_OF_MEDIA` | The poll finds the device not active | `_wait_until_finished` |
| `ERROR` | The Web API call in `play()` raises. Payload: `spotify playback error` | `on_track_error` |
| `ERROR` | No confirmation arrives in `start_timeout` seconds after `play()`. Payload: `spotify playback error` | `_wait_until_finished`, `on_track_error` |

The plugin never reports `STOPPED`. `stop()` asks Spotify to pause, because the Web API has no stop. It then clears the track. ovos-media reports the stop itself. A `spotifyd.end_of_track` or `spotifyd.stop` that comes directly after the stop reports nothing. A `spotifyd.pause` after the stop (spotifyd sends one for the pause that `stop()` asked for) reports `PAUSED` with the track of the message, and a later `spotifyd.end_of_track` then reports `END_OF_MEDIA` for that track. ovos-media ignores a report from a backend that is not its current backend.

`play()` only asks the device, and it records that the start of this play is awaited. The first confirmation reports `TRACK_START` and clears the record, under one lock. The other confirmation of the same play reports nothing. A poll thread confirms only the start of its own play, so the poll of a replaced track does not take the start of the next track. Thus the track that `play()` asked for gets one `TRACK_START`. Other `TRACK_START` events can follow:

- For a context uri (artist, album or playlist), when the poll confirms first, the `spotifyd.play` of the first track reports a second `TRACK_START` with the uri of that track.
- For a switch, when the poll sees the device playing before `spotifyd.change` arrives, `spotifyd.change` and `spotifyd.play` report `TRACK_START` for the new track.

`stop()`, a failed start, an error, a start from the Spotify app and the end of the track clear the record. When the Web API call fails, or no confirmation arrives in `start_timeout` seconds, the plugin reports `ERROR`. A `spotifyd.play` that arrives after the `ERROR` of `start_timeout` reports `TRACK_START`.

When the plugin knows no URI for an end, it reports nothing. An end that names a replaced track carries that track's URI, so ovos-media can drop it as stale.

---
[← Configuration](configuration.md) · [Home](index.md) · [Legacy ovos-audio →](legacy-audio.md)
