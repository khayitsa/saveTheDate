# Greg & Leah — Save the Date (Flask)

The static save-the-date site, converted to a Flask app. The look and behaviour are unchanged
(hero, masonry gallery, lightbox with keyboard and swipe); the gallery is now rendered by Flask.

## Run locally

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py                   # http://127.0.0.1:5000
```

## Structure

```
app.py                  Flask app, photo scanning, event details
templates/base.html     Fonts, CSS, page shell
templates/index.html    Hero, gallery, lightbox markup, OG tags
templates/404.html      Simple not-found page
static/css/style.css    All styling
static/js/gallery.js    Lightbox and fade-in
static/images/          01.jpg ... 60.jpg, og.jpg
```

## Editing

- Names, date, tagline, hero photo and link-preview image: the `EVENT` dict at the top of `app.py`.
- Photos: any file named like `61.jpg` dropped into `static/images/` shows up in the gallery after a
  restart (sorted by filename; sizes are read automatically). `og.jpg` is only used for link previews.

## Deploy on PythonAnywhere

1. Upload this folder (e.g. to `/home/<user>/save-the-date-flask`) and create a virtualenv with
   `pip install -r requirements.txt`.
2. Web tab -> Add a new web app -> Manual configuration -> pick your Python version.
3. Set the virtualenv path, then edit the WSGI file so it contains:

   ```python
   import sys
   path = "/home/<user>/save-the-date-flask"
   if path not in sys.path:
       sys.path.insert(0, path)

   from app import app as application
   ```

4. (Optional, faster) Under Static files add URL `/static/` -> `/home/<user>/save-the-date-flask/static`.
5. Reload the web app.

`og:image` uses an absolute URL built from the request, so link previews work once the site is
on its real domain over HTTPS.
# saveTheDate
# saveTheDate
# saveTheDate
