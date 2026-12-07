from pathlib import Path
from flask import Flask, abort, render_template, request, send_from_directory

app = Flask(__name__)

SHARED_DIR = (Path(__file__).parent / "shared").resolve()
SHARED_DIR.mkdir(exist_ok=True)

PHOTO_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp", ".svg"}
VIDEO_EXTS = {".mp4", ".webm", ".ogg", ".mov", ".m4v"}


def safe_target(rel_path="", expect_dir=False):
    target = (SHARED_DIR / rel_path).resolve() if rel_path else SHARED_DIR
    if not target.is_relative_to(SHARED_DIR):
        abort(404)
    if expect_dir and not target.is_dir():
        abort(404)
    if not expect_dir and not target.is_file():
        abort(404)
    return target


def format_size(num_bytes):
    for unit in ("B", "KB", "MB", "GB"):
        if num_bytes < 1024 or unit == "GB":
            if unit in ("B", "KB"):
                return f"{round(num_bytes)} {unit}"
            return f"{num_bytes:.1f} {unit}"
        num_bytes /= 1024


def build_breadcrumbs(subpath):
    crumbs = [{"name": "/shared", "path": ""}]
    if not subpath:
        return crumbs
    acc = []
    for part in Path(subpath).parts:
        acc.append(part)
        crumbs.append({"name": part, "path": "/".join(acc)})
    return crumbs


@app.route("/")
@app.route("/browse/<path:subpath>")
def home(subpath=""):
    current_dir = safe_target(subpath, expect_dir=True)
    folders, photos, videos, files = [], [], [], []

    for item in sorted(current_dir.iterdir(), key=lambda p: p.name.lower()):
        rel_path = item.relative_to(SHARED_DIR).as_posix()
        if item.is_dir():
            try:
                count = sum(1 for _ in item.iterdir())
            except OSError:
                count = 0
            folders.append({"name": item.name, "rel_path": rel_path, "count": count})
        elif item.is_file():
            ext_lower = item.suffix.lower()
            entry = {
                "name": item.name,
                "rel_path": rel_path,
                "ext": ext_lower.lstrip(".").upper() or "FILE",
                "size": format_size(item.stat().st_size),
            }
            if ext_lower in PHOTO_EXTS:
                photos.append(entry)
            elif ext_lower in VIDEO_EXTS:
                videos.append(entry)
            else:
                files.append(entry)

    return render_template(
        "index.html",
        folders=folders,
        photos=photos,
        videos=videos,
        files=files,
        breadcrumbs=build_breadcrumbs(subpath),
    )


@app.route("/watch/<path:filename>")
def watch(filename):
    safe_target(filename, expect_dir=False)
    parent = Path(filename).parent.as_posix()
    parent_path = "" if parent == "." else parent
    return render_template("watch.html", filename=filename, parent_path=parent_path)


@app.route("/files/<path:filename>")
def serve_file(filename):
    safe_target(filename, expect_dir=False)
    download = request.args.get("download") == "1"

    return send_from_directory(
        SHARED_DIR,
        filename,
        as_attachment=download,
        conditional=True,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
