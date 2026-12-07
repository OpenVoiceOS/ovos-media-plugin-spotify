"""Regression test: a track that ends naturally (``_wait_until_finished``
polls spotify and finds the target device inactive, no stop() ever
called) must report ``PlaybackEvent.END_OF_MEDIA``. An explicit ``stop()``
clears the track, so the same end-of-track callback after it reports
nothing. When the device reports the stopped track again after ``stop()``,
its end reports ``PlaybackEvent.STOPPED``.

Also covers the bool contract on ``_stop()``: it must return True/False
instead of None.
"""
import threading
import unittest
from unittest.mock import MagicMock, patch

from ovos_plugin_manager.templates.media import PlaybackEvent
from ovos_utils.fakebus import FakeBus

from ovos_media_plugin_spotify import SpotifyOCPAudioService

X = "spotify:track:x"


def _service():
    bus = FakeBus()
    events = []

    with patch("ovos_media_plugin_spotify.SpotifyClient"), \
         patch("ovos_media_plugin_spotify.SpotifydEvents"):
        svc = SpotifyOCPAudioService.__new__(SpotifyOCPAudioService)
        svc.spotify = MagicMock()
        svc.device_name = "OVOS"
        svc.hooks = MagicMock()
        svc.bus = bus
        svc.meta = {}
        svc._event_reporter = None
        svc._stop_requested = False
        svc._now_playing = "spotify:track:x"
        svc._last_sync_ts = 12345.0
        svc._paused = False
        svc._poll_id = 0
        svc._awaited_poll = 0
        svc._start_lock = threading.Lock()
    svc.bind_event_reporter(lambda event, **data: events.append((event, data)))
    return svc, events


class TestNaturalEndOfMedia(unittest.TestCase):

    def test_natural_track_end_reports_end_of_media(self):
        svc, events = _service()

        # simulate _wait_until_finished's polling finding the device
        # inactive, with no stop() ever called by us
        svc.on_track_end()

        matches = [e for e in events if e[0] is PlaybackEvent.END_OF_MEDIA]
        self.assertTrue(matches,
                         f"natural end-of-media never reported "
                         f"PlaybackEvent.END_OF_MEDIA; saw: {events}")
        self.assertEqual(matches[0][1].get("uri"), "spotify:track:x")

    def test_natural_end_never_touches_the_bus(self):
        svc, _ = _service()
        recorded = []
        svc.bus.on("ovos.common_play.media.state",
                   lambda msg: recorded.append(msg))
        svc.bus.on("ovos.common_play.player.state",
                   lambda msg: recorded.append(msg))

        svc.on_track_end()

        self.assertEqual(recorded, [],
                          "v2 backend must never emit ovos.common_play.* "
                          "itself - the daemon owns that wire")

    def test_stop_returns_bool(self):
        svc, _ = _service()
        self.assertIs(svc.stop(), True)

    def test_stop_clears_the_track_and_reports_nothing(self):
        """_stop() is a pure ask. It clears the track, so a late end
        callback reports nothing: ovos-media reports the stop itself."""
        svc, events = _service()

        svc.stop()
        svc.on_track_end()
        self.assertEqual(events, [])
        self.assertIsNone(svc._now_playing)
        self.assertFalse(svc._stop_requested)

    def test_natural_end_of_the_next_track_after_stop_reports_end_of_media(self):
        svc, events = _service()

        svc.stop()
        svc.load_track("spotify:track:y")
        svc.on_track_start("spotify:track:y")
        svc.on_track_end()
        self.assertEqual(
            [(event, data.get("uri")) for event, data in events],
            [(PlaybackEvent.TRACK_START, "spotify:track:y"),
             (PlaybackEvent.END_OF_MEDIA, "spotify:track:y")])

    def _after_stop(self, hooks):
        svc, events = _service()
        svc.load_track(X)
        svc.on_track_start(X)
        svc.stop()
        events.clear()
        for hook in hooks:
            hook(svc)(X)
        return [(event, data.get("uri")) for event, data in events]

    def test_end_after_stop_pause_and_resume_reports_stopped(self):
        """The host stopped the play and no start was reported, so the end
        reports STOPPED; the PAUSED after stop() and the missing
        TRACK_START are issue 79."""
        self.assertEqual(
            self._after_stop([lambda s: s.on_track_pause,
                              lambda s: s.on_track_resume,
                              lambda s: s.on_track_end]),
            [(PlaybackEvent.PAUSED, X),
             (PlaybackEvent.RESUMED, X),
             (PlaybackEvent.STOPPED, X)])

    def test_end_after_stop_and_resume_reports_stopped(self):
        """The host stopped the play and no start was reported, so the end
        reports STOPPED; the missing TRACK_START is issue 79."""
        self.assertEqual(
            self._after_stop([lambda s: s.on_track_resume,
                              lambda s: s.on_track_end]),
            [(PlaybackEvent.STOPPED, X)])


if __name__ == "__main__":
    unittest.main()
