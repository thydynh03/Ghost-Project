"""Validate a local, post-edit voice cue sheet. No network or audio processing."""
import json
import math
import sys
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def duration(value):
    require(type(value) in (int, float) and math.isfinite(value) and value > 0,
            f"Thời lượng sai {value!r}")
    return value


def interval(pair, limit, label):
    start, end = pair
    require(all(type(t) in (int, float) for t in pair) and 0 <= start < end <= limit,
            f"{label} vượt mốc hoặc đảo thời gian {pair}")
    return start, end


def unique(pairs):
    data = {}
    for key, value in pairs:
        require(key not in data, f"Trùng khóa {key}")
        data[key] = value
    return data


def check(doc):
    total = duration(doc["duration"])
    takes = doc["takes"]
    require(isinstance(takes, dict) and takes, "Thiếu câu nguồn")
    for key, take in takes.items():
        require(key.strip() and take["text"].strip() and take["role"].strip(),
                f"Câu trống {key}")
        file_id, start, end = take["source"]
        interval((start, end), duration(doc["sources"][file_id]), key)
    require(isinstance(doc["play"], list) and doc["play"], "Thiếu lịch phát")
    last, lanes, mouths = -1, {}, {}
    for index, cue in enumerate(doc["play"], 1):
        key = cue["take"]
        role = takes[key]["role"]
        label = f"Lượt {index} ({key})"
        start, end = interval(cue["at"], total, label)
        require(start >= last, f"{label} sai thứ tự phát")
        last = start
        lane = cue.get("lane", "voice")
        require(isinstance(lane, str) and lane.strip(), f"{label} thiếu làn")
        require(start >= lanes.get(lane, 0), f"{label} chồng tiếng trên làn {lane}")
        lanes[lane] = end
        mode = cue["mode"]
        require(mode in ("on", "off", "narration"), f"{label} sai loại thoại")
        require(cue["mouth"] == (role if mode == "on" else None), f"{label} sai vai nhép")
        if mode == "on":
            require(start >= mouths.get(role, 0), f"{label} trùng khẩu hình")
            mouths[role] = end
    print(f"OK · {len(takes)} câu nguồn · {len(doc['play'])} lượt phát · {total} giây")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("python check_cues.py cues.json")
    try:
        check(json.loads(Path(sys.argv[1]).read_text("utf-8-sig"), object_pairs_hook=unique))
    except (OSError, KeyError, ValueError, TypeError, AttributeError, OverflowError) as error:
        sys.exit(f"Lỗi bảng thoại – {error}")
