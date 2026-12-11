from fastapi import FastAPI
from search_engine.engine import SearchEngine
from main import load_document
from fastapi.staticfiles import StaticFiles

documents = load_document("data_stackoverflow.json")
engine = SearchEngine(documents)

app = FastAPI()

@app.get("/search")
def search(q: str, limit: int = 10):
    results = engine.search(q,limit)
    if results:
        return {"query": q, "original_query": q, "results": results, "query_is_changed": False}

    corrected_query = engine.correct_search(q)
    if corrected_query is not None:
        return {"query": corrected_query, "original_query": q, "results": engine.search(corrected_query, limit), "query_is_changed": True}
    else:
        return {"query": q, "original_query": q, "results": [], "query_is_changed": False}


@app.get("/suggest")
def suggest(q: str, limit: int = 10):
    return engine.suggest(q, limit)

app.mount("/", StaticFiles(directory="static", html=True), name="static")
