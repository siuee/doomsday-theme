"""Shared helpers for the Doomsday Theme growth tools (standard library only)."""

from __future__ import annotations

import datetime as _dt
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
UNAVAILABLE = "unavailable"


def load_config(path=None):
    cfg_path = Path(path) if path else HERE / "config.json"
    with open(cfg_path, encoding="utf-8") as fh:
        return json.load(fh)


def today_utc():
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%d")


def now_utc_iso():
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_text(rel_path, root=REPO_ROOT):
    """Return file text, or None if the file does not exist / cannot be read."""
    try:
        return (Path(root) / rel_path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


def exists(rel_path, root=REPO_ROOT):
    return (Path(root) / rel_path).exists()


def output_dir(cfg):
    out = REPO_ROOT / cfg.get("output_dir", "tools/growth/output")
    out.mkdir(parents=True, exist_ok=True)
    return out


def find_token(cfg):
    """Return (token, env_var_name) from the first non-empty configured env var, never printing the value."""
    for name in cfg["api"].get("token_env_vars", []):
        value = os.environ.get(name, "").strip()
        if value:
            return value, name
    return None, None


def http_get_json(url, cfg, token=None, timeout=None):
    """GET a JSON document.

    Returns (data, error). Exactly one of them is None. ``error`` is a short, token-free description.
    """
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": cfg["api"].get("user_agent", "doomsday-theme-growth-tools"),
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout or cfg["api"].get("timeout_seconds", 20)) as resp:
            return json.loads(resp.read().decode("utf-8")), None
    except urllib.error.HTTPError as exc:
        return None, "HTTP %d" % exc.code
    except urllib.error.URLError as exc:
        return None, "network error (%s)" % getattr(exc, "reason", exc)
    except (TimeoutError, OSError) as exc:
        return None, "network error (%s)" % exc
    except ValueError:
        return None, "invalid JSON response"


def http_status(url, cfg, timeout=None, method="GET"):
    """Return (status_code, error). status_code is None when the request could not be made."""
    req = urllib.request.Request(
        url,
        method=method,
        headers={"User-Agent": cfg["api"].get("user_agent", "doomsday-theme-growth-tools")},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout or cfg["api"].get("timeout_seconds", 20)) as resp:
            return resp.status, None
    except urllib.error.HTTPError as exc:
        return exc.code, None
    except urllib.error.URLError as exc:
        return None, "network error (%s)" % getattr(exc, "reason", exc)
    except (TimeoutError, OSError) as exc:
        return None, "network error (%s)" % exc


def png_size(path):
    """Return (width, height) of a PNG, or None."""
    import struct

    try:
        with open(path, "rb") as fh:
            head = fh.read(24)
    except OSError:
        return None
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])


def write_json(path, data):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, indent=2, sort_keys=False)
        fh.write("\n")
