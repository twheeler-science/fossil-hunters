#!/usr/bin/env python3
"""Compare a local release candidate with the approved student build. Never publishes."""
import argparse
import json
import re
from pathlib import Path


def media(path):
    html = path.read_text(encoding="utf-8")
    markers = list(re.finditer(r"^const privateMedia\s*=\s*", html, flags=re.MULTILINE))
    if len(markers) != 1:
        raise ValueError(f"{path.name}: missing or ambiguous media block")
    obj, _ = json.JSONDecoder().raw_decode(html[markers[0].end():])
    if not isinstance(obj, dict):
        raise ValueError(f"{path.name}: this is not a packed student build")
    portrait, clips = obj.get("portrait"), obj.get("clips")
    if not isinstance(portrait, str) or not re.fullmatch(r"data:image/webp;base64,[A-Za-z0-9+/=]+", portrait):
        raise ValueError(f"{path.name}: portrait missing or invalid")
    if not isinstance(clips, list) or len(clips) != 26:
        raise ValueError(f"{path.name}: expected 26 recordings")
    for n, clip in enumerate(clips, 1):
        if not isinstance(clip, dict) or not all(isinstance(clip.get(k), str) and clip[k].strip()
                                                  for k in ("src", "caption", "cue")):
            raise ValueError(f"{path.name}: recording {n} is missing a clip, caption, or cue")
        if not re.fullmatch(r"data:audio/mpeg;base64,[A-Za-z0-9+/=]+", clip["src"]):
            raise ValueError(f"{path.name}: recording {n} does not contain embedded audio")
    return portrait, clips


def verify(approved, candidate):
    old_portrait, old_clips = media(approved)
    new_portrait, new_clips = media(candidate)
    if old_portrait != new_portrait:
        raise ValueError("portrait differs from the approved student build")
    for n, (old, new) in enumerate(zip(old_clips, new_clips), 1):
        for k in ("src", "caption", "cue"):
            if old[k] != new[k]:
                raise ValueError(f"recording {n} has a different {k}")
    return len(new_clips)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("approved", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    try:
        count = verify(args.approved, args.candidate)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Media check failed: {exc}\n")
    print(f"Media check passed: approved portrait and {count} recordings, captions, and cues unchanged.")


if __name__ == "__main__":
    main()
