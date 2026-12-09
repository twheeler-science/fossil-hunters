#!/usr/bin/env python3
"""Pack the teacher preview locally. Do not put originals or output in Git."""
import argparse
import base64
import json
from pathlib import Path

CUES = {"welcome", "fuel", "rare", "research", "museum", "rescue", "expedition", "archive"}
TOKEN = "const privateMedia = null; // PRIVATE_MEDIA_INSERTION_POINT"

def data_url(path, mime):
    data = path.read_bytes()
    if not data:
        raise ValueError(f"Empty media file: {path.name}")
    return f"data:{mime};base64," + base64.b64encode(data).decode("ascii")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("manifest", type=Path, help="JSON with portrait (WebP path) and clips (26 path/caption/cue records)")
    p.add_argument("output", type=Path, help="Private standalone HTML; store outside the Git checkout")
    args = p.parse_args()
    if args.output.resolve().is_relative_to(args.source.resolve().parent):
        p.error("Preview output must be outside the public source directory")
    config = json.loads(args.manifest.read_text(encoding="utf-8"))
    files = args.manifest.resolve().parent
    clips = config["clips"]
    if len(clips) != 26 or len({(files / c["path"]).resolve() for c in clips}) != 26:
        p.error("Exactly 26 distinct recordings are required")
    if not all(c["cue"] in CUES and c["caption"].strip() for c in clips):
        p.error("Assign each verified transcript a valid cue and a caption")
    media = {"portrait": data_url(files / config["portrait"], "image/webp"),
             "clips": [{"caption": c["caption"], "cue": c["cue"],
                        "src": data_url(files / c["path"], "audio/mpeg")} for c in clips]}
    html = args.source.read_text(encoding="utf-8")
    if html.count(TOKEN) != 1:
        p.error("Missing or ambiguous private-media insertion point")
    literal = json.dumps(media, ensure_ascii=True).replace("<", "\\u003c")
    args.output.write_text(html.replace(TOKEN, "const privateMedia = " + literal + ";"), encoding="utf-8")

if __name__ == "__main__":
    main()
