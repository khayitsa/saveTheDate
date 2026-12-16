"""Greg & Leah — Save the Date (Flask)."""
from pathlib import Path

from flask import Flask, render_template, url_for
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "static" / "images"

# Edit these to change the page text without touching the template.
EVENT = {
    "partners": ("Greg", "Leah"),
    "date_text": "June 2028",
    # Leah's wording, one paragraph per line.
    "message": [
        "We’re getting married in 2028 and would love for you to join us.",
        "We’re currently planning for June 2028 in South Africa, although both the date and location are subject to change.",
        "For now, we wanted to give you a little advance notice so you can pencil us into your calendars.",
        "More details to follow.",
    ],
    "hero_image": "34.jpg",   # file in static/images
    "hero_alt": "Greg proposing to Leah under the ivy-covered stone pillars",
    "finale_image": "35.jpg",  # the arched photo at the bottom of the page
    "finale_alt": "Greg and Leah holding hands in the stone gazebo",
    "og_image": "og.jpg",     # file in static/images
}

# The ten gallery photos, in layout order (files in static/images).
# Swap any file name to change a photo; the layout keeps its shape.
GALLERY = ["58.jpg", "16.jpg", "21.jpg", "31.jpg", "44.jpg",
           "53.jpg", "45.jpg", "32.jpg", "24.jpg", "36.jpg"]

app = Flask(__name__)
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 60 * 60 * 24 * 7  # cache static files for a week


def _load_photos():
    """Read each gallery photo's size once at startup,
    so the browser can reserve space and avoid layout jumps while loading."""
    photos = []
    for name in GALLERY:
        path = IMAGE_DIR / name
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
        finale_url=url_for("static", filename=f"images/{EVENT['finale_image']}"),
        og_image_url=url_for("static", filename=f"images/{EVENT['og_image']}", _external=True),
    )


@app.errorhandler(404)
def not_found(_e):
    return render_template("404.html", event=EVENT), 404


if __name__ == "__main__":
    app.run(debug=True)
