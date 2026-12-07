"""``play()`` asks the device. ``TRACK_START`` follows the confirmation: a
``spotifyd.play`` message or a poll that finds the device playing.
"""
import threading
import time
import unittest
from unittest.mock import MagicMock, patch

from ovos_bus_client.message import Message
from ovos_plugin_manager.templates.media import PlaybackEvent
from ovos_utils.fakebus import FakeBus

import ovos_media_plugin_spotify
from ovos_media_plugin_spotify import SpotifyOCPAudioService

DEVICE = "OVOS"
URI = "spotify:track:4uLU6hMCjMI75M1A2tKUQC"
TRACK_ID = URI.split(":")[-1]
STARTED = (PlaybackEvent.TRACK_START, {"uri": URI})


def _wait(cond, timeout=3.0):
    deadline = time.time() + timeout
    while time.time() < deadline:
        if cond():
            return True
        time.sleep(0.005)
    return cond()


class TestConfirmedStart(unittest.TestCase):
    def setUp(self):
        self.bus = FakeBus()
        self.client = MagicMock()
        self.client.devices = [{"name": DEVICE, "id": "dev-1", "is_active": True}]
        self.client.is_playing.return_value = False
        with patch.object(ovos_media_plugin_spotify, "SpotifyClient",
                          return_value=self.client):
            self.backend = SpotifyOCPAudioService({"identifier": DEVICE},
                                                  bus=self.bus)
        self.backend.poll_interval = 0.01
        self.events = []
        self.started = threading.Event()
        self.backend.bind_event_reporter(self._record)
        self.backend.load_track(URI)
        self.addCleanup(self.backend.stop)

    def _record(self, event, **data):
        self.events.append((event, data))
        if event is PlaybackEvent.TRACK_START:
            self.started.set()

    def _spotifyd_play(self):
        self.bus.emit(Message("spotifyd.play", {"track_id": TRACK_ID,
                                                "duration": "1000",
                                                "position": "0"}))

    def _pollers(self):
        return [t for t in threading.enumerate()
                if t._target == self.backend._wait_until_finished]

    def _settle(self):
        """Stop the backend and wait until the poll thread has ended."""
        self.backend.stop()
        self.assertTrue(_wait(lambda: not self._pollers()))

    def test_play_reports_nothing_before_a_confirmation(self):
        self.backend.play()
        time.sleep(self.backend.poll_interval * 5)
        self.assertEqual(self.events, [])
        self.client.play.assert_called_once_with([URI], dev_id="dev-1")

    def test_spotifyd_play_confirms_the_start(self):
        self.backend.play()
        self.assertEqual(self.events, [])
        self._spotifyd_play()
        self.assertEqual(self.events, [STARTED])
        self._spotifyd_play()  # a second play of the track is a resume
        self.assertEqual(self.events, [STARTED])

    def test_poll_confirms_the_start_without_spotifyd(self):
        self.backend.play()
        time.sleep(self.backend.poll_interval * 5)
        self.assertEqual(self.events, [])
        self.client.is_playing.return_value = True
        self.assertTrue(self.started.wait(3))
        self._settle()
        self.assertEqual(self.events, [STARTED])

    def test_both_confirmations_report_one_start(self):
        gate = threading.Barrier(2)

        def playing(dev_id):
            gate.wait(3)
            return True

        self.client.is_playing.side_effect = playing
        self.backend.play()

        def bus_thread():
            gate.wait(3)
            self._spotifyd_play()

        t = threading.Thread(target=bus_thread)
        t.start()
        t.join(3)
        self._settle()
        self.assertEqual(self.events, [STARTED])

    def test_two_confirmations_at_one_time_report_one_start(self):
        """Without the lock, the two threads read the flag before one of
        them clears it."""
        both_read = threading.Barrier(2)

        class Gated(SpotifyOCPAudioService):
            @property
            def _start_awaited(self):
                awaited = self.__dict__["_start_awaited"]
                try:
                    both_read.wait(0.2)
                except threading.BrokenBarrierError:
                    pass
                return awaited

            @_start_awaited.setter
            def _start_awaited(self, awaited):
                self.__dict__["_start_awaited"] = awaited

        self.backend.poll_interval = 60  # the poll thread reads the flag too
        self.backend.play()
        self.backend.__class__ = Gated
        threads = [threading.Thread(target=self._spotifyd_play)
                   for _ in range(2)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(3)
        self.assertEqual(self.events, [STARTED])

    def test_a_start_that_the_device_does_not_confirm_is_an_error(self):
        self.backend.start_timeout = 0
        self.backend.play()
        self.assertTrue(_wait(lambda: self.events))
        self.assertTrue(_wait(lambda: not self._pollers()))
        self.assertEqual(self.events, [(PlaybackEvent.ERROR, {
            "uri": URI, "error": "spotify playback error"})])

    def test_failed_start_reports_only_the_error(self):
        self.client.play.side_effect = RuntimeError("no device")
        self.backend.play()
        self.client.is_playing.return_value = True
        time.sleep(self.backend.poll_interval * 5)
        self.assertEqual(self.events, [(PlaybackEvent.ERROR, {
            "uri": URI, "error": "spotify playback error"})])
        self.assertEqual(self._pollers(), [])

    def test_stop_before_a_confirmation_ends_the_poll_silently(self):
        self.backend.play()
        self.assertEqual(len(self._pollers()), 1)
        self.backend.stop()
        self.client.is_playing.return_value = True
        self.assertTrue(_wait(lambda: not self._pollers()))
        self.assertEqual(self.events, [])


if __name__ == "__main__":
    unittest.main()
