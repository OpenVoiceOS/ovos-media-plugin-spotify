"""``play()`` asks the device. ``TRACK_START`` follows the confirmation: a
``spotifyd.play`` message or a poll that finds the device playing.
"""
import threading
import time
import unittest
from unittest.mock import MagicMock, PropertyMock, patch

from ovos_bus_client.message import Message
from ovos_plugin_manager.templates.media import PlaybackEvent
from ovos_utils.fakebus import FakeBus

import ovos_media_plugin_spotify
from ovos_media_plugin_spotify import SpotifyOCPAudioService
from ovos_media_plugin_spotify.spotify_client import SpotifyClient

DEVICE = "OVOS"
URI = "spotify:track:4uLU6hMCjMI75M1A2tKUQC"
TRACK_ID = URI.split(":")[-1]
STARTED = (PlaybackEvent.TRACK_START, {"uri": URI})
URI_B = "spotify:track:1301WleyT98MSxVHPZCA6M"
ERROR = (PlaybackEvent.ERROR, {"uri": URI, "error": "spotify playback error"})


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

    def _spotifyd_pause(self):
        self.bus.emit(Message("spotifyd.pause", {"track_id": TRACK_ID,
                                                 "duration": "1000",
                                                 "position": "0"}))

    def _kinds(self):
        return [event for event, _ in self.events]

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
    def test_spotifyd_play_during_start_request_confirms_the_start(self):
        def play_with_early_event(*args, **kwargs):
            self._spotifyd_play()

        self.client.play.side_effect = play_with_early_event

        self.backend.play()

        self.assertEqual(self.events, [STARTED])
        self.client.is_playing.assert_not_called()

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
            def _awaited_poll(self):
                awaited = self.__dict__["_awaited_poll"]
                try:
                    both_read.wait(1.0)
                except threading.BrokenBarrierError:
                    pass
                return awaited

            @_awaited_poll.setter
            def _awaited_poll(self, awaited):
                self.__dict__["_awaited_poll"] = awaited

        # the poll thread must not read the flag through the gate
        poll_release = threading.Event()
        self.backend._wait_until_finished = lambda uri, poll_id: poll_release.wait(5)
        self.addCleanup(poll_release.set)
        self.backend.play()
        self.backend.__class__ = Gated
        threads = [threading.Thread(target=self._spotifyd_play)
                   for _ in range(2)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(3)
        self.assertEqual(self.events, [STARTED])
        self.backend.__class__ = SpotifyOCPAudioService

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


    def test_poll_of_a_replaced_play_does_not_take_its_start(self):
        """The poll of A is inside is_playing() while the host plays B."""
        in_poll, release = threading.Event(), threading.Event()
        self.addCleanup(release.set)
        calls = []

        def gated(dev_id):
            calls.append(dev_id)
            if len(calls) == 1:
                in_poll.set()
                release.wait(5)
            return True

        self.client.is_playing.side_effect = gated
        self.backend.play()
        self.assertTrue(in_poll.wait(5))
        self.backend.load_track(URI_B)
        self.backend.play()
        release.set()
        self.assertTrue(self.started.wait(3))
        self.assertTrue(_wait(lambda: len(self._pollers()) == 1))
        self.assertEqual(self.events,
                         [(PlaybackEvent.TRACK_START, {"uri": URI_B})])
        self.assertEqual(self.backend._now_playing, URI_B)
        self.client.devices = [{"name": DEVICE, "id": "dev-1",
                                "is_active": False}]
        self.assertTrue(_wait(lambda: not self._pollers()))
        self.assertEqual(self.events,
                         [(PlaybackEvent.TRACK_START, {"uri": URI_B}),
                          (PlaybackEvent.END_OF_MEDIA, {"uri": URI_B})])

    def test_bound_of_a_replaced_play_reports_no_error(self):
        """The poll of A passes its deadline while the start of B is awaited."""
        in_poll, release = threading.Event(), threading.Event()
        self.addCleanup(release.set)
        calls = []

        def gated(dev_id):
            calls.append(dev_id)
            if len(calls) == 1:
                in_poll.set()
                release.wait(5)
                return False
            return True

        self.client.is_playing.side_effect = gated
        self.backend.start_timeout = 0
        self.backend.play()
        self.assertTrue(in_poll.wait(5))
        self.backend.start_timeout = 30
        self.backend.load_track(URI_B)
        self.backend.play()
        release.set()
        self.assertTrue(self.started.wait(3))
        self.assertTrue(_wait(lambda: len(self._pollers()) == 1))
        self._settle()
        self.assertEqual(self.events,
                         [(PlaybackEvent.TRACK_START, {"uri": URI_B})])

    def test_device_list_error_while_awaited_ends_in_the_bound(self):
        reads = []

        def devices():
            reads.append(1)
            if len(reads) == 1:  # the read of play()
                return [{"name": DEVICE, "id": "dev-1", "is_active": True}]
            raise RuntimeError("web api down")

        type(self.client).devices = PropertyMock(side_effect=devices)
        self.backend.start_timeout = 0.05
        self.backend.play()
        self.assertTrue(_wait(lambda: self.events))
        self.assertTrue(_wait(lambda: not self._pollers()))
        self.assertEqual(self.events, [ERROR])

    def test_end_of_track_clears_the_awaited_start(self):
        self.backend.play()
        self.bus.emit(Message("spotifyd.end_of_track", {}))
        self.assertTrue(_wait(lambda: not self._pollers()))
        self._spotifyd_pause()
        self._spotifyd_play()
        self.assertEqual(self.events[0],
                         (PlaybackEvent.END_OF_MEDIA, {"uri": URI}))
        self.assertNotIn(PlaybackEvent.TRACK_START, self._kinds())

    def test_stop_clears_the_awaited_start(self):
        self.backend.play()
        self._settle()
        self._spotifyd_pause()
        self._spotifyd_play()
        self.assertNotIn(PlaybackEvent.TRACK_START, self._kinds())

    def test_failed_start_clears_the_awaited_start(self):
        self.client.play.side_effect = RuntimeError("no device")
        self.backend.play()
        self._spotifyd_pause()
        self._spotifyd_play()
        self.assertEqual(self.events[0], ERROR)
        self.assertNotIn(PlaybackEvent.TRACK_START, self._kinds())

    def test_start_from_the_app_clears_the_awaited_start(self):
        self.backend.play()
        self.bus.emit(Message("spotifyd.change", {"track_id": TRACK_ID}))
        self._spotifyd_play()
        self._settle()
        self.assertEqual(self.events, [STARTED])

    def test_awaited_start_skips_the_end_check(self):
        self.client.devices = [{"name": DEVICE, "id": "dev-1",
                                "is_active": False}]
        polls = threading.Semaphore(0)

        def not_playing(dev_id):
            polls.release()
            return False

        self.client.is_playing.side_effect = not_playing
        self.backend.play()
        for _ in range(5):
            if not polls.acquire(timeout=1):
                break
        self.assertEqual(self.events, [])
        self._settle()
        self.assertEqual(self.events, [])

    def test_bound_after_a_hook_start_reports_no_error(self):
        """The hook confirms the start while the poll is in is_playing()."""
        later_read = threading.Event()
        hooked = []

        def devices():
            if hooked:
                later_read.set()
            return [{"name": DEVICE, "id": "dev-1", "is_active": True}]

        def hook_then_not_playing(dev_id):
            if not hooked:
                hooked.append(1)
                self._spotifyd_play()
            return False

        type(self.client).devices = PropertyMock(side_effect=devices)
        self.client.is_playing.side_effect = hook_then_not_playing
        self.backend.start_timeout = 0
        self.backend.play()
        later_read.wait(3)
        self._settle()
        self.assertEqual(self.events, [STARTED])


    def _replace_play_after_take(self, before_play=lambda: None):
        """The first take of a poll runs load_track(B) and play() before
        it returns, on the poll thread."""
        take = self.backend._take_awaited
        replaced = []

        def take_then_replace(poll_id=None):
            taken = take(poll_id)
            if taken and poll_id is not None and not replaced:
                replaced.append(poll_id)
                before_play()
                self.backend.load_track(URI_B)
                self.backend.play()
            return taken

        self.backend._take_awaited = take_then_replace
        return replaced

    def test_play_after_the_take_of_a_poll_keeps_the_next_start(self):
        self.client.is_playing.return_value = True
        replaced = self._replace_play_after_take()
        self.backend.play()
        self.assertTrue(self.started.wait(3))
        self.assertTrue(replaced)
        self.assertTrue(_wait(lambda: len(self._pollers()) == 1))
        self.assertEqual(self.events,
                         [(PlaybackEvent.TRACK_START, {"uri": URI_B})])
        self.assertEqual(self.backend._now_playing, URI_B)
        self.client.devices = [{"name": DEVICE, "id": "dev-1",
                                "is_active": False}]
        self.assertTrue(_wait(lambda: not self._pollers()))
        self.assertEqual(self.events,
                         [(PlaybackEvent.TRACK_START, {"uri": URI_B}),
                          (PlaybackEvent.END_OF_MEDIA, {"uri": URI_B})])

    def test_play_after_the_take_of_the_bound_reports_no_error(self):
        playing = []
        self.client.is_playing.side_effect = lambda dev_id: bool(playing)

        def b_plays():
            self.backend.start_timeout = 30
            playing.append(1)

        self.backend.start_timeout = 0
        replaced = self._replace_play_after_take(b_plays)
        self.backend.play()
        self.assertTrue(self.started.wait(3))
        self.assertTrue(replaced)
        self.assertTrue(_wait(lambda: len(self._pollers()) == 1))
        self._settle()
        self.assertEqual(self.events,
                         [(PlaybackEvent.TRACK_START, {"uri": URI_B})])
        self.assertEqual(self.backend._now_playing, None)


class TestStartOnAnIdleDevice(unittest.TestCase):
    """The real SpotifyClient over a fake spotipy object."""

    def test_poll_reads_a_new_device_list_after_the_start(self):
        idle = {"name": DEVICE, "id": "dev-1", "type": "Speaker",
                "is_active": False}
        active = dict(idle, is_active=True)
        api = MagicMock()
        api.devices.side_effect = [{"devices": [idle]},
                                   {"devices": [active]}]
        api.current_user_playing_track.return_value = {"is_playing": True}
        client = SpotifyClient()
        client._spotify = api
        with patch.object(ovos_media_plugin_spotify, "SpotifyClient",
                          return_value=client):
            backend = SpotifyOCPAudioService({"identifier": DEVICE},
                                             bus=FakeBus())
        backend.poll_interval = 0.01
        backend.start_timeout = 0.5
        events = []
        backend.bind_event_reporter(
            lambda event, **data: events.append((event, data)))
        backend.load_track(URI)
        backend.play()
        self.assertTrue(_wait(lambda: events))
        backend.stop()
        self.assertTrue(_wait(lambda: not [
            t for t in threading.enumerate()
            if t._target == backend._wait_until_finished]))
        self.assertEqual(events, [STARTED])
        self.assertEqual(api.devices.call_count, 2)
        self.assertEqual(api.current_user_playing_track.call_count, 1)


if __name__ == "__main__":
    unittest.main()
