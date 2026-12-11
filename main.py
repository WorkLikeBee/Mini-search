import json
from search_engine.engine import SearchEngine



def load_document(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def main():
    try:
        documents = load_document("data_stackoverflow.json")
    except FileNotFoundError:
        print("data_stackoverflow.json not found. Run `python fetch_data.py` first to download questions (uses 10 API requests).")
        return

    engine = SearchEngine(documents)

    while True:
        query = input("Enter query: ").strip()
        if query.lower() == "q":
            break

        if query.endswith("*"):
            result = engine.suggest(query[:-1])
            label = "Did you mean: " if result["corrected"] else "Suggestions: "
            print(label, result["suggestions"] if result["suggestions"] else "No suggestions")
            continue

        results = engine.search(query)
        if not results:
            corrected_query = engine.correct_search(query)
            if corrected_query is not None:
                print(f'Showing results for "{corrected_query}"')
                results = engine.search(corrected_query)

            else:
                print("Result not found")
                continue

        for doc in results:
            print(f"[{doc['id']}] {doc['title']}  |  {doc['link']}")

if __name__ == "__main__":
    main()
