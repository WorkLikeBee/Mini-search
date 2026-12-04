from fastapi import FastAPI
from search_engine.engine import SearchEngine
from main import load_document
from fastapi.staticfiles import StaticFiles

documents = load_document("data_stackoverflow.json")
engine = SearchEngine(documents)

app = FastAPI()

@app.get("/search")
def search(q: str, limit: int = 10):
    return {"query": q, "results": engine.search(q, limit)}

@app.get("/suggest")
def suggest(q: str, limit: int = 10):
    return engine.suggest(q, limit)

app.mount("/", StaticFiles(directory="static", html=True), name="static")
