from fastapi import FastAPI, requests
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request

app = FastAPI()
templates = Jinja2Templates(directory="templates")


posts: list[dict] = [
    {
        "id": 1,
        "author": "Corey Schafer",
        "title": "FastAPI is Awesome",
        "content": "This framework is really easy to use and super fast.",
        "date_posted": "April 20, 2025",
    },
    {
        "id": 2,
        "author": "Jane Doe",
        "title": "Python is Great for Web Development",
        "content": "Python is a great language for web development, and FastAPI makes it even better.",
        "date_posted": "April 21, 2025",
    },
]

# @app.get("/", response_class=HTMLResponse, include_in_schema=False)         #trasa domowa/glowna
# @app.get("/posts", response_class=HTMLResponse, include_in_schema=False)      #teraz te trasy wyswietlaja sie w dokumentacji a to zle trzeba wykorzystac: include_in_schema=False

@app.get("/", include_in_schema=False)
@app.get("/posts", include_in_schema=False)
def home(request: Request):                                                                      #po dekoratorze definyjemy funckje
    return templates.TemplateResponse(request, "home.html",{ "posts": posts })


@app.get("/api/posts") #tworzymy trasę do pobierania postów
def get_posts():
    return posts