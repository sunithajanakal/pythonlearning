import fastapi

app = fastapi.FastAPI()

POSTS: list[dict] = [
    {"age": 25, "work": "SE", "Email": "Sunitha@gmail.com"},
    {"age": 26, "work": "SSE", "Email": "anitha@gmail.com"},
]


@app.get("/retrievelist", response_class=fastapi.responses.HTMLResponse)
def home():
    return f"<h1>{POSTS[0]['age']}</h1>"
