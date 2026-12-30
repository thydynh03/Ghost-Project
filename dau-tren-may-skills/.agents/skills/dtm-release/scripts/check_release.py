"""Check local CFR MP4 and optional delivery files, without extraction."""
import argparse
import hashlib
import json
import math
import subprocess
import sys
import zipfile
from fractions import Fraction
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def probe(path):
    require(path.is_file(), f"Thiếu tệp {path}")
    raw = subprocess.check_output([
        "ffprobe", "-v", "error", "-protocol_whitelist", "file", "-show_streams",
        "-show_format", "-of", "json", str(path.resolve())
    ])
    return json.loads(raw)


def digest(stream):
    h = hashlib.sha256()
    for block in iter(lambda: stream.read(1024 * 1024), b""):
        h.update(block)
    return h.digest()


def same(archive, path, extensions):
    members = [i for i in archive.infolist()
               if not i.is_dir() and Path(i.filename).suffix.lower() in extensions]
    require(len(members) == 1, f"ZIP cần đúng một tệp thuộc {extensions}")
    with archive.open(members[0]) as packed, path.open("rb") as local:
        require(digest(packed) == digest(local), f"ZIP khác tệp rời {path.name}")


def check(opts):
    width, fps, seconds = opts.width, opts.fps, opts.seconds
    require(width > 0 and fps > 0 and math.isfinite(seconds) and seconds > 0,
            "Thông số dự kiến phải dương và hữu hạn")
    if opts.zip and not opts.cover:
        raise ValueError("Khi kiểm ZIP cần truyền --cover")
    info = probe(opts.movie)
    require(opts.movie.suffix.lower() == ".mp4" and "mp4" in info["format"]["format_name"],
            "Cần MP4")
    tracks = info["streams"]
    require(sorted(t["codec_type"] for t in tracks) == ["audio", "video"],
            "Cần một luồng hình và một luồng tiếng")
    video = next(t for t in tracks if t["codec_type"] == "video")
    audio = next(t for t in tracks if t["codec_type"] == "audio")
    require(video["codec_name"] == "h264" and video["pix_fmt"] == "yuv420p"
            and audio["codec_name"] == "aac", "Cần H.264 yuv420p và AAC")
    require(video["width"] == width and (video["height"] == opts.height if opts.height else video["height"] * 9 == width * 16),
            "Sai kích thước khung hình")
    require(Fraction(video["avg_frame_rate"]) == fps, "Sai fps trung bình")
    frames = int(video["nb_frames"])
    require(frames == round(seconds * fps), f"Số khung khác dự kiến, thực tế {frames}")
    tolerance = max(0.05, 1 / fps)
    durations = [float(t["duration"]) for t in tracks]
    require(all(abs(d - seconds) <= tolerance for d in durations)
            and abs(durations[0] - durations[1]) <= tolerance, "Sai thời lượng hình hoặc tiếng")
    offsets = [float(t["start_time"]) for t in tracks]
    require(abs(offsets[0] - offsets[1]) <= tolerance, "Lệch mốc đầu hình và tiếng")
    if opts.cover:
        image = probe(opts.cover)["streams"][0]
        require((image["codec_name"], image["width"], image["height"]) == ("mjpeg", 1080, 1920),
                "Cần JPG 1080 × 1920")
    if opts.zip:
        with zipfile.ZipFile(opts.zip) as archive:
            require(archive.testzip() is None, "ZIP lỗi CRC")
            same(archive, opts.movie, {".mp4"})
            same(archive, opts.cover, {".jpg", ".jpeg"})
    if opts.decode:
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-protocol_whitelist",
                        "file", "-i", str(opts.movie.resolve()), "-map", "0:v", "-map", "0:a",
                        "-f", "null", "-"], check=True)
    print(f"OK · {width} × {video['height']} · {fps} fps · {frames} khung · {seconds} giây")
    print(f"JPG={bool(opts.cover)} ZIP={bool(opts.zip)} Decode={opts.decode}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("movie", type=Path)
    parser.add_argument("--height", type=int, help="Explicit height, default portrait 9:16")
    parser.add_argument("--width", type=int, required=True)
    parser.add_argument("--fps", type=int, required=True)
    parser.add_argument("--seconds", type=float, required=True)
    parser.add_argument("--cover", type=Path)
    parser.add_argument("--zip", type=Path)
    parser.add_argument("--decode", action="store_true")
    try:
        check(parser.parse_args())
    except (OSError, ValueError, KeyError, IndexError, ArithmeticError, RuntimeError,
            zipfile.BadZipFile, subprocess.CalledProcessError) as error:
        sys.exit(f"Lỗi kiểm tra – {error}")
