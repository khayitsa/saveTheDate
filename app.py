"""Greg & Leah — Save the Date (Flask)."""
import re
from pathlib import Path

from flask import Flask, render_template, url_for
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "static" / "images"

# Edit these to change the page text without touching the template.
EVENT = {
    "partners": ("Greg", "Leah"),
    "date_text": "June 2028",
    "tagline": "Greg & Leah are getting married",
    "hero_image": "30.jpg",   # file in static/images
    "og_image": "og.jpg",     # file in static/images
}

# Gallery photos are named 01.jpg, 02.jpg, ... (og.jpg is only for link previews).
_PHOTO_RE = re.compile(r"^\d+\.jpe?g$", re.IGNORECASE)

app = Flask(__name__)
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 60 * 60 * 24 * 7  # cache static files for a week


def _load_photos():
    """Scan static/images once at startup and read each photo's size,
    so the browser can reserve space and avoid layout jumps while loading."""
    photos = []
    for path in sorted(IMAGE_DIR.iterdir(), key=lambda p: p.name):
        if not _PHOTO_RE.match(path.name):
            continue
        with Image.open(path) as im:
            width, height = im.size
        photos.append({"file": path.name, "width": width, "height": height})
    return photos


PHOTOS = _load_photos()


@app.route("/")
def index():
    return render_template(
        "index.html",
        event=EVENT,
        photos=PHOTOS,
        hero_url=url_for("static", filename=f"images/{EVENT['hero_image']}"),
        og_image_url=url_for("static", filename=f"images/{EVENT['og_image']}", _external=True),
    )


@app.errorhandler(404)
def not_found(_e):
    return render_template("404.html", event=EVENT), 404


if __name__ == "__main__":
    app.run(debug=True)
