"""spotifyd player event hook: sends one ``spotifyd.*`` bus message per event.

spotifyd config: ``on_song_change_hook = "ovos-spotifyd-hook"``
"""
import os
import time

from ovos_bus_client.message import Message
from ovos_bus_client.util import get_mycroft_bus

# spotifyd PLAYER_EVENT -> (message type, {message key: environment variable})
EVENTS = {
    "start": ("spotifyd.start", {"position": "POSITION_MS", "track_id": "TRACK_ID"}),
    "play": ("spotifyd.play", {"position": "POSITION_MS", "duration": "DURATION_MS",
                               "track_id": "TRACK_ID"}),
    "pause": ("spotifyd.pause", {"position": "POSITION_MS", "duration": "DURATION_MS",
                                 "track_id": "TRACK_ID"}),
    "load": ("spotifyd.load", {"position": "POSITION_MS", "track_id": "TRACK_ID"}),
    "volumeset": ("spotifyd.volume", {"volume": "VOLUME"}),
    "preloading": ("spotifyd.preloading", {"track_id": "TRACK_ID"}),
    "endoftrack": ("spotifyd.end_of_track", {"track_id": "TRACK_ID"}),
    "change": ("spotifyd.change", {"old_track_id": "OLD_TRACK_ID", "track_id": "TRACK_ID"}),
    "stop": ("spotifyd.stop", {"track_id": "TRACK_ID"}),
}

# milliseconds; spotifyd passes every value as a string
INT_KEYS = ("position", "duration")


def main():
    event = EVENTS.get(os.environ.get("PLAYER_EVENT"))
    if event is None:
        return
    msg_type, keys = event
    data = {key: os.environ.get(var) for key, var in keys.items()}
    for key in INT_KEYS:
        if key in data:
            data[key] = int(data[key] or 0)

    bus = get_mycroft_bus()
    bus.emit(Message(msg_type, data))
    time.sleep(1)  # let the client send the message before close
    bus.close()


if __name__ == "__main__":
    main()
