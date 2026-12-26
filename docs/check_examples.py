"""Compare the tables and JSON examples of the docs with the source.

Reads the source as text and AST. It imports nothing from the package.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "ovos_media_plugin_spotify"
FAILED = []


def text(path):
    return (ROOT / path).read_text(encoding="utf-8")


def tree(name):
    return ast.parse((PKG / name).read_text(encoding="utf-8"))


def check(what, documented, code):
    ok = documented == code
    print(f"{'ok  ' if ok else 'FAIL'} {what}: {documented!r}")
    if not ok:
        print(f"     code: {code!r}")
        FAILED.append(what)


def rows(page, first_header):
    """Body rows of the table of *page* whose first header is *first_header*."""
    found, inside = [], False
    for line in text(page).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|"):
            inside = False
        elif cells[0] == first_header:
            inside = True
        elif inside and not set(cells[0]) <= set(":- "):
            found.append(cells)
    return found


def row(page, label):
    for line in text(page).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and cells[0] == label:
            return cells[1]
    return ""


def ticks(cell):
    return re.findall(r"`([^`]+)`", cell)


def json_blocks(page):
    return [json.loads(b) for b in re.findall(r"```json\n(.*?)```", text(page), re.S)]


def assigned(name, target):
    for node in ast.walk(tree(name)):
        if isinstance(node, ast.Assign):
            left = node.targets[0]
            if getattr(left, "id", getattr(left, "attr", None)) == target:
                return ast.literal_eval(node.value)
    raise KeyError(target)


def function(name, wanted):
    return next(n for n in ast.walk(tree(name))
                if isinstance(n, ast.FunctionDef) and n.name == wanted)


def config_reads(name):
    return [n for n in ast.walk(tree(name))
            if isinstance(n, ast.Call)
            and ast.unparse(n.func) == "self.config.get"]


def config_keys(name):
    return sorted({n.args[0].value for n in config_reads(name)})


def config_defaults(name):
    """(key, default cell) for each key that the module reads."""
    return sorted({(n.args[0].value,
                    "none" if len(n.args) == 1 else f"`{ast.unparse(n.args[1])}`")
                   for n in config_reads(name)})


def written(node, device):
    """The value of a literal of autoconfigure.py for the device name."""
    if isinstance(node, ast.Dict):
        return {written(k, device): written(v, device)
                for k, v in zip(node.keys, node.values)}
    if isinstance(node, ast.List):
        return [written(e, device) for e in node.elts]
    if isinstance(node, ast.Name):
        return device
    if isinstance(node, ast.Call):
        return device.replace(*[a.value for a in node.args])
    if isinstance(node, ast.BinOp):
        return written(node.left, device) + written(node.right, device)
    return node.value


project = tomllib.loads(text("pyproject.toml"))["project"]

# entry points
code = {(group, name, obj)
        for group, entries in project["entry-points"].items()
        for name, obj in entries.items()}
code |= {("console_scripts", n, o) for n, o in project["scripts"].items()}
documented = {tuple(ticks(c)[0] for c in r)
              for r in rows("docs/configuration.md", "Group")}
check("entry points", sorted(documented), sorted(code))

# the config that autoconfigure writes
entries = {}
for node in ast.walk(tree("autoconfigure.py")):
    if isinstance(node, ast.Assign) and isinstance(node.value, ast.Dict) \
            and node.value.keys:
        section = ast.unparse(node.targets[0].value)
        entries[section] = written(node.value, "OVOS-Kitchen")
example = json_blocks("docs/configuration.md")[0]
check("media entry", example["media"]["audio_players"]["spotify-OVOS-Kitchen"],
      entries["cfg['media']['audio_players']"])
check("legacy entry", example["Audio"]["backends"]["spotify-OVOS-Kitchen"],
      entries["cfg['Audio']['backends']"])

module = next(iter(project["entry-points"]["opm.media.audio"]))
for page in ("README.md", "docs/legacy-audio.md"):
    for block in json_blocks(page):
        for entry in block.get("media", {}).get("audio_players", {}).values():
            check(f"{page} module", entry["module"], module)
            check(f"{page} keys", sorted(entry), ["identifier", "module"])
        for entry in block.get("Audio", {}).get("backends", {}).values():
            check(f"{page} legacy keys", sorted(entry),
                  ["active", "identifier", "type"])

# keys that the plugin reads
for page in ("README.md", "docs/configuration.md"):
    section = text(page).split("### Plugin keys")[-1]
    first = re.search(r"\| Key \|.*\n\|.*\n((?:\|.*\n)+)", section).group(1)
    check(f"{page} plugin keys and defaults",
          sorted(re.findall(r"^\| `(\w+)` \| ([^|]*?) \|", first, re.M)),
          config_defaults("__init__.py"))
check("legacy plugin keys", ticks(row("docs/legacy-audio.md", "Plugin key")),
      config_keys("audio.py"))

# fixed values
volume = assigned("spotify_client.py", "DEFAULT_VOLUME")
divisor = next(n.right.value for n in ast.walk(function("__init__.py", "lower_volume"))
               if isinstance(n, ast.BinOp))
cache = next(n.comparators[0].value
             for n in ast.walk(function("spotify_client.py", "devices"))
             if isinstance(n, ast.Compare) and isinstance(n.ops[0], ast.Gt))
check("fixed values",
      [int(r[1]) for r in rows("docs/configuration.md", "Value")],
      [volume, int(volume / divisor), assigned("__init__.py", "poll_interval"),
       assigned("__init__.py", "start_timeout"), cache])

# spotifyd hook events
events = assigned("spotifyd_hook.py", "EVENTS")
documented = {ticks(r[0])[0]: (ticks(r[1])[0], sorted(ticks(r[2])))
              for r in rows("docs/requirements.md", "`PLAYER_EVENT`")}
check("hook events", documented,
      {k: (v[0], sorted(v[1])) for k, v in events.items()})

# OAuth
page = "docs/requirements.md"
check("token name", ticks(row(page, "Token name"))[0], assigned("auth.py", "TOKEN_ID"))
check("redirect URI", ticks(row(page, "Redirect URI"))[0],
      assigned("auth.py", "REDIRECT_URI"))
check("scopes", ticks(row(page, "OAuth scopes"))[0], assigned("auth.py", "SCOPE"))
variable, default = next(
    (n.args[0].value, n.args[1]) for n in ast.walk(function("auth.py", "main"))
    if isinstance(n, ast.Call) and ast.unparse(n.func) == "os.environ.get")
leaf = next(k.value.args[1].value for n in ast.walk(function("auth.py", "main"))
            if isinstance(n, ast.Call)
            for k in n.keywords if k.arg == "cache_path")
# xdg_config_home() is ~/.config when XDG_CONFIG_HOME is not set
directory = "".join(
    "~/.config" if isinstance(v, ast.FormattedValue)
    and ast.unparse(v.value) == "xdg_config_home()" else v.value
    for v in default.values)
check("token cache", ticks(row(page, "spotipy token cache")),
      [f"${variable}/{leaf}", f"{directory}/{leaf}"])

# dependencies
check("dependencies", ticks(row(page, "Declared dependencies")),
      project["dependencies"])

# legacy types
types = next(ast.literal_eval(n.comparators[0])
             for n in ast.walk(function("audio.py", "load_service"))
             if isinstance(n, ast.Compare) and isinstance(n.ops[0], ast.In))
check("legacy types", ticks(row("docs/legacy-audio.md", "Accepted `type` values")),
      types)

legacy = "docs/legacy-audio.md"
group = "mycroft.plugin.audioservice"
check("legacy entry point",
      [ticks(row(legacy, "Entry-point group")), ticks(row(legacy, "Entry-point name"))],
      [[group], list(project["entry-points"][group])])
active = next(n.args[1].value for n in ast.walk(function("audio.py", "load_service"))
              if isinstance(n, ast.Call) and len(n.args) == 2
              and getattr(n.args[0], "value", None) == "active")
check("legacy active default", ticks(row(legacy, "`active` default")),
      [str(active).lower()])
for block in json_blocks(legacy):
    for entry in block["Audio"]["backends"].values():
        check("legacy type", entry["type"] in types, True)

# events: report() names, plus the two that report_track_end() gives
source = text("ovos_media_plugin_spotify/__init__.py")
reported = set(re.findall(r"self\.report\(PlaybackEvent\.(\w+)", source))
if "self.report_track_end(" in source:
    reported |= {"END_OF_MEDIA", "STOPPED"}
check("playback events",
      sorted({ticks(r[0])[0] for r in rows("docs/events.md", "Event")}),
      sorted(reported))

# the index lists each page
check("index pages",
      sorted(set(re.findall(r"^\| \[[^]]+\]\(([a-z-]+\.md)\)",
                            text("docs/index.md"), re.M))),
      sorted(p.name for p in (ROOT / "docs").glob("*.md") if p.name != "index.md"))

print(f"{len(FAILED)} difference(s)")
sys.exit(1 if FAILED else 0)
