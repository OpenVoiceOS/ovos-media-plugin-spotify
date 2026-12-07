"""MediaBackend v2 conformance of ``SpotifyOCPAudioService``.

The fake player is the mock ``SpotifyClient`` of ``test_lifecycle`` plus
spotifyd: each Web API call that spotifyd answers emits the ``spotifyd.*``
message that spotifyd sends, on the plugin's ``FakeBus``.
"""
from unittest.mock import patch

import pytest
from ovos_bus_client.message import Message
from ovos_utils.fakebus import FakeBus
from ovoscope.media_backend import MediaBackendConformanceHarness

import ovos_media_plugin_spotify
from ovos_media_plugin_spotify import SpotifyOCPAudioService
from test_lifecycle import DEVICE_NAME, _mock_client


class TestSpotifyConformance(MediaBackendConformanceHarness):
    SUPPORTS_PAUSE = True
    SUPPORTS_FAILED_START = True
    SUPPORTS_LATE_EVENT = True
    CHECK_FAILED_START_ORDER = True
    CHECK_RESUME_NO_TRACK_START = True
    CHECK_STOP_WHILE_PAUSED = True
    CHECK_REPLAY = True
    CHECK_FAILED_START_WHILE_PLAYING = True
    REQUIRE_PAUSED = True
    LATE_EVENT_IS_REPORTED = True
    CHECK_STOP_BEFORE_START = True

    uri_a = "spotify:track:aaaaaaaaaaaaaaaaaaaaaa"
    uri_b = "spotify:track:bbbbbbbbbbbbbbbbbbbbbb"

    def make_backend(self):
        self.bus = FakeBus()
        client = _mock_client()
        with patch.object(ovos_media_plugin_spotify, "SpotifyClient",
                          return_value=client):
            backend = SpotifyOCPAudioService({"identifier": DEVICE_NAME},
                                             bus=self.bus)
        backend.spotify = client
        backend.poll_interval = 0.001
        self._device_uri = None
        client.play.side_effect = lambda uris, dev_id=None: self._play(uris[0])
        client.pause.side_effect = lambda dev_id=None: self._spotifyd(
            "spotifyd.pause", backend.hooks.current_uri)
        client.resume.side_effect = lambda dev_id=None: self._spotifyd(
            "spotifyd.play", backend.hooks.current_uri)
        return backend

    def _play(self, uri):
        # spotifyd sends "change" when a new track replaces a playing one
        if self._device_uri and self._device_uri != uri:
            self.bus.emit(Message("spotifyd.change", {
                "old_track_id": self._device_uri.split(":")[-1],
                "track_id": uri.split(":")[-1]}))
        self._device_uri = uri
        self._spotifyd("spotifyd.play", uri)

    def _spotifyd(self, topic, uri):
        if self._holding and topic == "spotifyd.play":
            self._held = uri
            return
        # spotifyd_hooks.py copies position and duration from the
        # environment, so they are strings
        if uri:
            self.bus.emit(Message(topic, {"track_id": uri.split(":")[-1],
                                          "duration": "1000", "position": "0"}))

    _holding = False
    _held = None

    def hold_next_start(self):
        # the Web API play() returns, the device confirms later
        self._holding = True
        self.addCleanup(self.release_start)

    def release_start(self):
        self._holding = False
        if self._held:
            uri, self._held = self._held, None
            self._spotifyd("spotifyd.play", uri)

    def finish_track(self):
        # the poll thread that play() starts sees the inactive device
        self.backend.spotify.devices[0]["is_active"] = False

    def fail_track(self):
        # spotifyd has no error event, and production never calls
        # on_track_error() with no uri: this proves only the uri on ERROR.
        self.backend.on_track_error()

    def fail_next_start(self):
        self.backend.spotify.play.side_effect = RuntimeError("no device")

    def late_event_from(self, uri):
        self._spotifyd("spotifyd.end_of_track", uri)

    @pytest.mark.xfail(strict=True, reason=(
        "OpenVoiceOS/ovos-media-plugin-spotify#65: the spotifyd pause that "
        "stop() asks for reports PAUSED after stop()"))
    def test_stop_reports_only_stopped(self):
        super().test_stop_reports_only_stopped()

    @pytest.mark.xfail(strict=True, reason=(
        "OpenVoiceOS/ovos-media-plugin-spotify#65: the spotifyd pause that "
        "stop() asks for reports PAUSED after stop()"))
    def test_stop_during_track_switch_reports_only_stopped(self):
        super().test_stop_during_track_switch_reports_only_stopped()

    @pytest.mark.xfail(strict=True, reason=(
        "OpenVoiceOS/ovos-media-plugin-spotify#68: a late spotifyd "
        "end_of_track names the current track, not its track_id"))
    def test_late_event_carries_earlier_uri(self):
        super().test_late_event_carries_earlier_uri()

    @pytest.mark.xfail(strict=True, reason=(
        "OpenVoiceOS/ovos-media-plugin-spotify#69: play() reports "
        "TRACK_START before spotify.play() fails"))
    def test_failed_start_reports_no_track_start(self):
        super().test_failed_start_reports_no_track_start()

    @pytest.mark.xfail(strict=True, reason=(
        "OpenVoiceOS/ovos-media-plugin-spotify#69: play() reports "
        "TRACK_START before spotify.play() fails"))
    def test_failed_start_while_playing_names_new_track(self):
        super().test_failed_start_while_playing_names_new_track()

    @pytest.mark.xfail(strict=True, reason=(
        "OpenVoiceOS/ovos-media-plugin-spotify#73: a spotifyd play after "
        "stop() reports TRACK_START and no STOPPED; "
        "#65: the spotifyd pause that stop() asks for reports PAUSED "
        "after stop()"))
    def test_stop_before_track_start_reports_only_stopped(self):
        super().test_stop_before_track_start_reports_only_stopped()
