# Playback events
<!-- agent-hint
covers: which PlaybackEvent the ovos-media backend reports, and the cause of each one
source: ovos_media_plugin_spotify/__init__.py:SpotifyOCPAudioService, ovos_media_plugin_spotify/spotifyd.py:SpotifydEvents
generated: no
verify: python3 docs/check_examples.py
see: legacy-audio.md
-->

This page tells you which `PlaybackEvent` the `ovos-media` backend of this plugin reports, and what causes each one. The legacy `ovos_spotify` service uses other callbacks. See [Legacy ovos-audio](legacy-audio.md).

## Example

A track that plays to its end on a spotifyd 0.3.5 device gives this sequence, when spotifyd sends no `spotifyd.change` for it:

```text
load_track(uri)        -> keeps the uri, returns True, reports nothing
play()                 -> calls start_playback of the Web API, reports nothing
                          starts a thread that polls Spotify every 2 s
spotifyd.play          -> TRACK_START(uri), the first confirmation of the start
                          (the poll reports it when it sees the device
                          play before the message arrives)
spotifyd.play          -> same track id: nothing more
spotifyd.end_of_track  -> END_OF_MEDIA(uri)
```

The example does not show `spotifyd.start` and `spotifyd.load`, which report nothing here. spotifyd can also send `spotifyd.change` before `spotifyd.play`, for example when a new track replaces a playing one. `spotifyd.change` then reports `TRACK_START`, and the `spotifyd.play` that follows reports nothing.

After the end, spotifyd 0.3.5 can send `spotifyd.change` and `spotifyd.pause` for the track that ended. The plugin then reports `TRACK_START` and `PAUSED` after `END_OF_MEDIA`.

When a user pauses the track in the Spotify app, `spotifyd.pause` gives `PAUSED`. The next `spotifyd.play` with the same track id gives `RESUMED`.

## How the plugin reports

The backend is a remote backend, and the Connect device plays the audio. The plugin sends no playback state on the message bus. It calls `self.report(...)` or `self.report_track_end(...)` of `ovos-plugin-manager`.

`pause()` and `resume()` report nothing. `pause()` asks Spotify to pause when the device plays. `resume()` asks Spotify to resume only after a `spotifyd.pause` message ([#70](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/70)).

The [backend events page of ovos-media](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/backend-events.md) tells what the daemon does with each event.

## Reference

| Event | Cause | Code |
| :--- | :--- | :--- |
| `TRACK_START` | `spotifyd.play` for the track of `play()`, while the start is awaited | `on_track_resume` |
| `TRACK_START` | The poll finds the device playing, while the start is awaited | `_wait_until_finished` |
| `TRACK_START` | `spotifyd.play` with a track id that differs from the last one | `SpotifydEvents.on_spotify_play` |
| `TRACK_START` | `spotifyd.change`, for example a skip in the Spotify app | `SpotifydEvents.on_spotify_change` |
| `PAUSED` | `spotifyd.pause`, when the plugin is not paused | `on_track_pause` |
| `RESUMED` | `spotifyd.play` with the same track id, when the plugin is paused and no start is awaited | `on_track_resume` |
| `END_OF_MEDIA` | `spotifyd.end_of_track` or `spotifyd.stop` | `on_track_end` |
| `END_OF_MEDIA` | The poll finds the device not active | `_wait_until_finished` |
| `STOPPED` | An end that names a track, after a `stop()` that returned `True` and before the next play or `TRACK_START`. When the pause request of `stop()` fails, such an end reports `END_OF_MEDIA`. See [Stop](#stop) | `on_track_end`, `report_track_end` |
| `ERROR` | `SpotifyClient.play` raises in `play()`, for example because the device is not in the list. A 403 reply to the start call is only logged, and the plugin then waits for a confirmation. Payload: `spotify playback error` | `on_track_error` |
| `ERROR` | No confirmation arrives in `start_timeout` seconds after `play()`. Payload: `spotify playback error` | `_wait_until_finished` |

### One TRACK_START for each play

`play()` only asks the device, and it records that the start of this play is awaited. The first confirmation clears the record under a lock, and then reports `TRACK_START`. The other confirmation of the same play reports nothing. A poll thread confirms only the start of its own play. Thus the poll of a replaced track does not take the start of the next track.

Other `TRACK_START` events can follow:

- `spotifyd.change` reports `TRACK_START`, also when it names the track that `play()` asked for.
- For an artist or an album uri, the `spotifyd.play` of the first track confirms the start with the track uri. When the poll confirmed first, this `spotifyd.play` reports a second `TRACK_START`, unless a `spotifyd.start`, `spotifyd.load` or `spotifyd.change` message named that track before it.

A stop, a failed start, an error, a start from the Spotify app and the end of the track also clear the record.

A `spotifyd.play` that arrives after the `ERROR` of the start timeout reports `TRACK_START`. This is not so when another message names the track between the `ERROR` and the `spotifyd.play`:

- After `spotifyd.start` or `spotifyd.load`, the `spotifyd.play` reports nothing.
- After `spotifyd.change`, that message reports `TRACK_START`, and the `spotifyd.play` reports nothing.
- After `spotifyd.pause`, that message reports `PAUSED`, and the `spotifyd.play` reports `RESUMED`.

### Stop

`stop()` asks Spotify to pause, because the Web API has no stop. It then clears the track and reports nothing. `ovos-media` reports the stop itself, and it ignores later reports of this backend until the next play.

An end that arrives directly after the stop reports nothing. spotifyd can send `spotifyd.pause` for the pause of `stop()`. The plugin then reports `PAUSED`, and a later end reports `STOPPED` ([#65](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/65)).

A `stop()` can come before the start is confirmed. The base class of `ovos-plugin-manager` then drops the first `TRACK_START` that arrives in 30 seconds, and calls `_stop()` again. A new `load_track()` or `play()` ends this window.

### Track uris

An end with no known uri reports nothing. The plugin does not read the `track_id` of `spotifyd.end_of_track`. A late end of the previous track thus reports the uri of the current track ([#68](https://github.com/OpenVoiceOS/ovos-media-plugin-spotify/issues/68)).

---
[← Configuration](configuration.md) · [Home](index.md) · [Legacy ovos-audio →](legacy-audio.md)
