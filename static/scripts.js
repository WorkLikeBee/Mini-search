const form = document.getElementById("search-form");
const input = document.getElementById("search-input");
const results = document.getElementById("results");
const suggestions = document.getElementById("suggestions");
const suggestLabel = document.getElementById("suggest-label");
const searchNote = document.getElementById("search-note");

let timer;

input.addEventListener("input", () => {
    clearTimeout(timer);
    timer = setTimeout(showSuggestions, 200);
});

form.addEventListener("submit", async (event) => {
    event.preventDefault();
    suggestions.textContent = "";
    suggestLabel.textContent = "";
    searchNote.textContent = "";
    const q = input.value.trim();
    if (!q) return;

    const response = await fetch(`/search?q=${encodeURIComponent(q)}`);
    const data = await response.json();

    results.textContent = "";

    if (data.results.length === 0){
        const li = document.createElement("li");
        li.textContent = "No results found";
        results.appendChild(li);
    }
    else{
        if (data.query_is_changed === true) {
            searchNote.textContent = `Showing results for "${data.query}"`;
        }

        for (const doc of data.results) {
            const li = document.createElement("li");
            const a = document.createElement("a");
            a.href = doc["link"];
            a.target = "_blank";
            a.textContent = doc["title"];
            li.appendChild(a);
            results.appendChild(li);
        }
    }
});

async function showSuggestions(){
    const text = input.value.trim();
    if (!text){
        suggestions.textContent = "";
        suggestLabel.textContent = "";
        return;
    }
    const response = await fetch(`/suggest?q=${encodeURIComponent(text)}`);
    const data = await response.json();

    if (input.value.trim() !== text){
        return;
    }
    if (data.corrected && data.suggestions.length > 0){
        suggestLabel.textContent = "Did you mean:";
    }
    else{
        suggestLabel.textContent = "";
    }

    suggestions.textContent = "";

    for (const each of data.suggestions){
        const li = document.createElement("li");
        li.textContent = each;
        suggestions.appendChild(li);

        li.addEventListener("click", () => {
            input.value = each;
            suggestions.textContent = "";
            suggestLabel.textContent = "";
            form.requestSubmit();
        });
    }
}

