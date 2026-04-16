from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI(title="Static HTML server for app.html")

# Serve any local static files (css/js) under /static if needed
static_dir = os.path.dirname(__file__)
app.mount("/static", StaticFiles(directory=static_dir), name="static")


@app.get("/", response_class=FileResponse)
def index():
    """Return the app.html file located in the project root."""
    path = os.path.join(os.path.dirname(__file__), "app.html")
    return FileResponse(path, media_type="text/html")


@app.get("/app.html", response_class=FileResponse)
def app_html():
    """Explicit route to return app.html."""
    path = os.path.join(os.path.dirname(__file__), "app.html")
    return FileResponse(path, media_type="text/html")
