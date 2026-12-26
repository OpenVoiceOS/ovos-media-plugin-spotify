"""ovos-spotifyd-hook: the spotifyd environment becomes one bus message."""
import os
import unittest
from unittest.mock import patch

from ovos_bus_client.message import Message
from ovos_utils.fakebus import FakeBus

from ovos_media_plugin_spotify import spotifyd_hook
from ovos_media_plugin_spotify.spotifyd import SpotifydEvents, SpotifydHooks

SPOTIFYD_VARS = ("PLAYER_EVENT", "TRACK_ID", "OLD_TRACK_ID", "POSITION_MS",
                 "DURATION_MS", "VOLUME", "PLAY_REQUEST_ID")


def run_hook(env, bus=None):
    """Run main() with only ``env`` set; return the messages it sent."""
    bus = bus or FakeBus()
    sent = []
    bus.on("message", lambda m: sent.append(Message.deserialize(m)))
    clean = {k: v for k, v in os.environ.items() if k not in SPOTIFYD_VARS}
    with patch.dict(os.environ, clean, clear=True), \
            patch.dict(os.environ, env, clear=False), \
            patch.object(spotifyd_hook, "get_mycroft_bus", return_value=bus) as factory, \
            patch.object(spotifyd_hook.time, "sleep"):
        spotifyd_hook.main()
    return sent, factory


class TestHookMessages(unittest.TestCase):
    def assertSends(self, env, msg_type, data):
        sent, _ = run_hook(env)
        self.assertEqual([(m.msg_type, m.data) for m in sent], [(msg_type, data)])
        return sent[0]

    def test_play_sends_integers(self):
        msg = self.assertSends(
            {"PLAYER_EVENT": "play", "POSITION_MS": "25726",
             "DURATION_MS": "163066", "TRACK_ID": "x"},
            "spotifyd.play", {"position": 25726, "duration": 163066, "track_id": "x"})
        self.assertIs(type(msg.data["position"]), int)
        self.assertIs(type(msg.data["duration"]), int)

    def test_start(self):
        self.assertSends({"PLAYER_EVENT": "start", "POSITION_MS": "218271", "TRACK_ID": "a"},
                         "spotifyd.start", {"position": 218271, "track_id": "a"})

    def test_pause(self):
        self.assertSends({"PLAYER_EVENT": "pause", "POSITION_MS": "97601",
                          "DURATION_MS": "163066", "TRACK_ID": "b"},
                         "spotifyd.pause", {"position": 97601, "duration": 163066, "track_id": "b"})

    def test_load(self):
        self.assertSends({"PLAYER_EVENT": "load", "POSITION_MS": "0", "TRACK_ID": "c"},
                         "spotifyd.load", {"position": 0, "track_id": "c"})

    def test_volumeset(self):
        self.assertSends({"PLAYER_EVENT": "volumeset", "VOLUME": "40166"},
                         "spotifyd.volume", {"volume": "40166"})

    def test_preloading(self):
        self.assertSends({"PLAYER_EVENT": "preloading", "TRACK_ID": "d"},
                         "spotifyd.preloading", {"track_id": "d"})

    def test_endoftrack(self):
        self.assertSends({"PLAYER_EVENT": "endoftrack", "TRACK_ID": "e"},
                         "spotifyd.end_of_track", {"track_id": "e"})

    def test_change(self):
        self.assertSends({"PLAYER_EVENT": "change", "OLD_TRACK_ID": "f", "TRACK_ID": "g"},
                         "spotifyd.change", {"old_track_id": "f", "track_id": "g"})

    def test_stop(self):
        self.assertSends({"PLAYER_EVENT": "stop", "TRACK_ID": "h"},
                         "spotifyd.stop", {"track_id": "h"})

    def test_missing_position_and_duration_give_zero(self):
        self.assertSends({"PLAYER_EVENT": "pause", "TRACK_ID": "i"},
                         "spotifyd.pause", {"position": 0, "duration": 0, "track_id": "i"})

    def test_unknown_event_sends_nothing_and_opens_no_bus(self):
        for env in ({"PLAYER_EVENT": "volume"}, {"PLAYER_EVENT": "sessionconnected"}, {}):
            sent, factory = run_hook(env)
            self.assertEqual(sent, [], env)
            factory.assert_not_called()


class TestReceiver(unittest.TestCase):
    def test_string_values_from_old_script(self):
        hooks = SpotifydHooks(FakeBus())
        hooks.on_spotify_play(Message("spotifyd.play", {
            "position": "25726", "duration": "163066", "track_id": "x"}))
        pos = hooks.get_track_position()
        self.assertGreaterEqual(pos, 25726)
        self.assertLessEqual(pos, 163066)
        self.assertEqual(hooks.get_track_length(), 163066)

    def test_hook_to_receiver(self):
        bus = FakeBus()
        hooks = SpotifydHooks(bus)
        run_hook({"PLAYER_EVENT": "pause", "POSITION_MS": "97601",
                  "DURATION_MS": "163066", "TRACK_ID": "x"}, bus)
        self.assertEqual(hooks.current_uri, "spotify:track:x")
        self.assertEqual(hooks.get_track_position(), 97601)
        self.assertEqual(hooks.get_track_length(), 163066)


class TestStoredValues(unittest.TestCase):
    """Each handler stores position and duration as int milliseconds."""

    def store(self, cls, handler, data):
        hooks = cls(FakeBus())
        getattr(hooks, handler)(Message("spotifyd.x", dict(data, track_id="x")))
        return hooks

    def assertMs(self, value, expected):
        self.assertEqual(value, expected)
        self.assertIs(type(value), int)

    def test_each_handler(self):
        for cls in (SpotifydHooks, SpotifydEvents):
            for handler, data, pos, length in (
                    ("on_spotify_start", {"position": "218271"}, 218271, None),
                    ("on_spotify_play", {"position": "25726", "duration": "163066"}, 25726, 163066),
                    ("on_spotify_pause", {"position": "97601", "duration": "163066"}, 97601, 163066),
                    ("on_spotify_load", {"position": "4321"}, 4321, None)):
                with self.subTest(cls=cls.__name__, handler=handler):
                    hooks = self.store(cls, handler, data)
                    self.assertMs(hooks._track_pos, pos)
                    if length is not None:
                        self.assertMs(hooks._track_len, length)

    def test_pause_without_duration_events(self):
        paused = []
        hooks = SpotifydEvents(FakeBus(), track_pause_callback=paused.append)
        hooks.on_spotify_pause(Message("spotifyd.pause", {
            "position": "97601", "duration": None, "track_id": "x"}))
        self.assertEqual(paused, ["spotify:track:x"])
        self.assertMs(hooks._track_pos, 97601)
        self.assertMs(hooks._track_len, 0)

    def test_pause_without_duration_hooks(self):
        hooks = self.store(SpotifydHooks, "on_spotify_pause",
                           {"position": "97601", "duration": None})
        self.assertEqual(hooks.current_uri, "spotify:track:x")
        self.assertMs(hooks._track_pos, 97601)
        self.assertMs(hooks._track_len, 0)

    def test_missing_or_empty_values_give_zero(self):
        for data in ({}, {"position": "", "duration": ""}):
            with self.subTest(data=data):
                hooks = self.store(SpotifydHooks, "on_spotify_play", data)
                self.assertMs(hooks._track_pos, 0)
                self.assertMs(hooks._track_len, 0)


if __name__ == "__main__":
    unittest.main()
