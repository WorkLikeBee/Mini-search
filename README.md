# Mini-search

**Live demo:** https://mini-search-engine.fastapicloud.dev

A full-text search engine built from scratch in Python, with BM25 ranking and trie-based autocomplete, searching about 900 of the most-voted Stack Overflow questions.

## Background

I found it interesting that when we ask Google to search for something, it shows the best match first. I built this project to learn how that works.

## Demo

```
Enter query: py*
Suggestions:  ['py', 'py2', 'pyenv', 'pypi', 'python', 'pythonic', 'pythonicest', 'pythonista', 'pyvenv']
Enter query: python
[762] What is the Python 3 equivalent of "python -m SimpleHTTPServer"  |  https://stackoverflow.com/questions/7943751/what-is-the-python-3-equivalent-of-python-m-simplehttpserver
[857] Null object in Python  |  https://stackoverflow.com/questions/3289601/null-object-in-python
[21] Does Python have a ternary conditional operator?  |  https://stackoverflow.com/questions/394809/does-python-have-a-ternary-conditional-operator
[709] Replacements for switch statement in Python?  |  https://stackoverflow.com/questions/60208/replacements-for-switch-statement-in-python
[125] How do I get the current time in Python?  |  https://stackoverflow.com/questions/415511/how-do-i-get-the-current-time-in-python
[830] How do I move a file in Python?  |  https://stackoverflow.com/questions/8858008/how-do-i-move-a-file-in-python
[210] How do I concatenate two lists in Python?  |  https://stackoverflow.com/questions/1720421/how-do-i-concatenate-two-lists-in-python
[166] How can I delete a file or folder in Python?  |  https://stackoverflow.com/questions/6996603/how-can-i-delete-a-file-or-folder-in-python
[177] How can I access environment variables in Python?  |  https://stackoverflow.com/questions/4906977/how-can-i-access-environment-variables-in-python
[614] Use a different Python version with virtualenv  |  https://stackoverflow.com/questions/1534210/use-a-different-python-version-with-virtualenv
Enter query: software*
Suggestions:  ['software']
Enter query: software
[799] Cycles in family tree software  |  https://stackoverflow.com/questions/6163683/cycles-in-family-tree-software
[481] What is move semantics?  |  https://stackoverflow.com/questions/3106110/what-is-move-semantics
[524] What is the difference between a process and a thread?  |  https://stackoverflow.com/questions/200469/what-is-the-difference-between-a-process-and-a-thread
[87] How is Docker different from a virtual machine?  |  https://stackoverflow.com/questions/16047306/how-is-docker-different-from-a-virtual-machine
Enter query: hide in b*
Suggestions:  ['hide in bar', 'hide in based', 'hide in be', 'hide in being', 'hide in but', 'hide in button', 'hide in buttons', 'hide in by']
Enter query: git commit r*
Suggestions:  ['git commit ran', 'git commit random', 'git commit re', 'git commit readable', 'git commit ready', 'git commit realise', 'git commit realized', 'git commit really', 'git commit rebase', 'git commit rebased']
Enter query: git commit
[175] What does cherry-picking a commit with Git mean?  |  https://stackoverflow.com/questions/9339429/what-does-cherry-picking-a-commit-with-git-mean
[528] How to undo "git commit --amend" done instead of "git commit"  |  https://stackoverflow.com/questions/1459150/how-to-undo-git-commit-amend-done-instead-of-git-commit
[9] How do I undo 'git add' before commit?  |  https://stackoverflow.com/questions/348170/how-do-i-undo-git-add-before-commit
[804] Remove a git commit which has not been pushed  |  https://stackoverflow.com/questions/1611215/remove-a-git-commit-which-has-not-been-pushed
[272] How do I get the hash for the current commit in Git?  |  https://stackoverflow.com/questions/949314/how-do-i-get-the-hash-for-the-current-commit-in-git
[2] How do I undo the most recent local commits in Git?  |  https://stackoverflow.com/questions/927358/how-do-i-undo-the-most-recent-local-commits-in-git
[566] How can I merge multiple commits onto another branch as a single squashed commit?  |  https://stackoverflow.com/questions/5308816/how-can-i-merge-multiple-commits-onto-another-branch-as-a-single-squashed-commit
[29] How do I revert a Git repository to a previous commit?  |  https://stackoverflow.com/questions/4114095/how-do-i-revert-a-git-repository-to-a-previous-commit
[664] How can I generate a Git patch for a specific commit?  |  https://stackoverflow.com/questions/6658313/how-can-i-generate-a-git-patch-for-a-specific-commit
[169] How do I make git use the editor of my choice for editing commit messages?  |  https://stackoverflow.com/questions/2596805/how-do-i-make-git-use-the-editor-of-my-choice-for-editing-commit-messages
Enter query: pyhton*
Did you mean:  ['python']
Enter query: javascript arrray*
Did you mean:  ['javascript array', 'javascript arrays']
Enter query: q
```

Typing `*` at the end of a query asks for suggestions, drawn from the real vocabulary of the questions. A normal query returns the 10 most relevant questions, each with a link to the original on Stack Overflow.

A full-text search engine builds a word-to-ID map from the dataset. It then uses the user's input to find the matching document(s) through the index, and ranks the results using the BM25 method. If the user is unsure of the spelling, they can type `*` at the end, and the engine will suggest words that start with what they typed. If nothing starts with it, the engine falls back to spelling correction and suggests the closest real words.

## Features

- Searches real Stack Overflow questions, fetched from the Stack Exchange API
- Multi-word search: documents matching any query word are returned, with documents matching the most important words ranked first
- Ranked results using BM25, showing the top 10 with links
- Prefix autocomplete, including the last word of a multi-word query
- Spelling correction with edit distance, so `pyhton*` suggests `python`
- Searches both question titles and text
- Case-insensitive search and punctuation handling
- Simple suffix stemming, so `sort`, `sorted`, and `sorting` match each other
- Web search page with live suggestions as you type, deployed on FastAPI Cloud

## How it works

**Getting the data** (`fetch_data.py`):

```
Stack Exchange API → page through results → skip duplicates and closed questions → clean HTML → number documents → save JSON
```

**Searching** (`search_engine/engine.py`):

```
query → tokenize + stem → inverted index lookup → union → rank (matched-word importance, then BM25) → top 10 results
```

1. **Tokenize:** lowercase the query, split it into words, and reduce each word to its stem (`sorting` → `sort`)
2. **Inverted index:** build a word-to-ID map covering each document's title and text
3. **Combine:** find every document that contains at least one query word
4. **Rank:** sort by the combined importance (IDF) of the query words each document contains, then by BM25 score, and show the top 10

**Web app** (`app.py`, `static/`): FastAPI serves the search page and two JSON routes, `GET /search?q=` and `GET /suggest?q=`. As the user types, the page waits 200 ms after the last keystroke (a debounce) before calling `/suggest`, so typing a word sends one request instead of one per letter, and responses for outdated input are ignored.

**Autocomplete:** the trie is a data structure built from nodes. Each node has a map of its children and a boolean that marks whether the path to it spells a complete word. A node can be the end of a word and still have children: "data" is a complete word, but it continues into "database" and "dataset." The trie has two main functions: insert a word, and autocomplete a prefix to give suggestions.
The autocomplete function walks down the path that matches the prefix, then explores every path below it in alphabetical order, collects each complete word it finds (up to a limit), and returns the suggestions in a list. For a multi-word query, only the last word is completed, and a suggestion is kept only if all of its words appear together in at least one document. The trie holds real words, not stems. When a suggestion is searched, it is stemmed like any other query.

**Spelling correction:** when autocomplete finds nothing, the last word is compared against every word in the vocabulary using Damerau-Levenshtein edit distance (the Optimal String Alignment version): the fewest single-letter inserts, deletes, substitutions, and transpositions (swapping two neighboring letters) that turn one word into the other. It is computed with dynamic programming: a table where each cell holds the distance between two prefixes, built from its three neighbors (diagonal, above, and left), plus the cell two steps back diagonally when the last two letters are swapped. Close words are sorted by distance, then by how many questions contain the word, then alphabetically, and kept only if the full phrase still finds a document.

**Full-search correction:** when `/search` finds nothing, the engine corrects every word of the query and searches again. The response keeps both versions: `query` is the text that was actually searched, `original_query` is what the user typed, and `query_is_changed` says whether they differ. This lets the page show "Showing results for python" and later offer "Search instead for pyhton".

## Design decisions

### Search engine

**Duplicate prevention in O(1).** Documents are indexed in increasing ID order, so if a word's posting list already contains the current document, it must be the last entry. Checking only the last element avoids an O(n) membership scan.

**Two-pointer intersection and union.** Each word's list of document IDs is already sorted, because documents are indexed in ID order. Two pointers walk both lists at once, always advancing the pointer at the smaller ID. Intersection keeps only IDs found in both lists; union (the merge step from merge sort) keeps every ID once. Both run in O(n + m) time, where n and m are the lengths of the two lists, and need no extra data structures like sets.

**Ranked by matched-word importance, then BM25.** Search returns documents containing any query word. Results are sorted by a two-part key: the total IDF of the distinct query words a document contains, then its BM25 score. Rare words count for more than common ones, so for `software developer in`, a question matching only "software" (in 4 of ~900 questions) outranks one matching "developer" + "in" ("in" appears in 611). Since every IDF is positive, a document matching all query words still always ranks first.

**IDF weighting instead of a stop word list.** A hand-picked stop word list would remove words like `in`, `is`, and `not`, which are meaningful in programming questions. Weighting each matched word by its IDF reduces the influence of common words automatically, adapts to the dataset, and needs no list to maintain.

**BM25 instead of plain TF-IDF.** Plain TF-IDF rewards a word every time it repeats, so long questions that mention a word often outrank short, focused ones. BM25 fixes this in two ways: term frequency saturates (the tenth repeat adds far less than the second), and each document's score is normalized by its length relative to the average (`k1 = 1.5`, `b = 0.75`). Document lengths are computed once from the term counts, so ranking needs no extra pass over the text. The matched-word importance stays the first sort key, so BM25 orders documents whose matched words carry the same total weight.

**Rank first, then trim.** All matching documents are ranked before the top 10 are taken. An earlier version trimmed to 10 before ranking, which kept the 10 lowest IDs instead of the 10 best matches.

**Filtering separate from ranking.** `search_query_any` finds candidate documents, and `rank_results` orders them by relevance. Keeping these as separate steps means each one can be tested and changed on its own.

**Term counts in a separate structure.** BM25 needs to know how many times each word appears in each document, but the inverted index only stores which documents contain a word. Instead of changing the index (which would have broken the intersection code), word counts live in their own dictionary: document ID → word → count.

**One shared source of searchable text.** A single `searchable_text` helper combines a document's title and text, and both the index and the term counts use it, so search and ranking can never see different words.

**Punctuation becomes a space.** Replacing punctuation with a space splits `linked-lists` into `linked` and `lists`, so either word finds the document. The tradeoff is that `don't` becomes `don` and `t`. Hyphenated terms are more common in technical text, so splitting was the better choice here.

**Simple suffix stemmer.** Words are reduced to a common stem (`sorting`, `sorted`, `sorts` → `sort`) so different forms match. The rules strip `-ing`, `-ed`, `-es`, and `-s`, but only when the remainder has at least 3 letters and a vowel, which protects words like `string`. A plain `-s` is also left alone after `ss`, `us`, or `is`, which protects `this`, `class`, and `status`. `-es` is only stripped after `s`, `x`, `z`, `ch`, or `sh`, so `files` becomes `file`, not `fil`. It is simpler than the Porter stemmer: `creating` and `create` don't match yet.

**Search uses stems, autocomplete uses real words.** The index and ranking use stemmed tokens, while the trie is built from the original words, so suggestions are always real words. Searching a suggestion stems it automatically.

**Trie for autocomplete.** Words that share a prefix share a path in the trie. Finding suggestions takes O(P + K) time, where P is the prefix length and K is the number of nodes below it, instead of checking every word in the vocabulary. The trie is built from the original (unstemmed) vocabulary, so suggestions are always real words.

**Autocomplete limit with early stopping.** Children are visited in sorted order, so the depth-first search finds words alphabetically. Once the limit is reached, the search stops instead of walking the rest of the trie, which keeps short prefixes fast on a large vocabulary.

**Validity checked during the search, not after.** `complete_query` passes the trie a small predicate function that checks whether a candidate phrase appears in at least one document. The depth-first search only counts words that pass, so it stops after finding 10 *valid* suggestions instead of 10 words that might all be filtered out later. The trie itself knows nothing about searching; it just calls the function it's given.

**Suggestions are stricter than search.** Search uses OR so it always tries to return something useful, but multi-word suggestions use AND: a suggestion is only shown if all of its words appear together in at least one document, so it never leads to a phrase that finds nothing.

**Edit limit scales with word length.** Short words allow 1 edit and longer words allow 2. With 2 edits, a 3-letter typo like `gti` matched 47 words (`api`, `btw`, `etc`...); with 1 edit it matches 2. Longer words need the extra edit, because a common typo like `phyton` is 2 edits from `python`.

**Ties broken by document frequency.** When two corrections are equally close, the one that appears in more questions comes first, so `gitt` suggests `git` before `gist`. The sort key is `(distance, -document_frequency, word)`: distance always wins, the negative frequency puts common words first, and alphabetical order is the last tiebreaker. Document frequency comes straight from the inverted index (the length of the word's posting list, looked up by its stem), so it needs no extra data.

**Spelling correction is a fallback, in its own function.** `correct_query` only runs when `complete_query` finds nothing, so normal prefix suggestions stay fast. Keeping them separate also lets the command line and the web page show corrections as "Did you mean" instead of mixing them in with completions.

**Checking every word instead of a fancier structure.** Comparing a word against all ~4,800 vocabulary words takes about 0.03 seconds, so a linear scan is fast enough at this size. A larger vocabulary would call for searching the trie with the edit-distance table, pruning branches that are already too far away.

**One engine, many front ends.** All setup lives in a `SearchEngine` class, built once from the documents. Its `search` and `suggest` methods return plain lists and dicts instead of printing, so the command line and the web API share the same code and only differ in how they display results. `suggest` returns `{"suggestions": [...], "corrected": bool}`, so callers can tell a completion from a spelling correction.

**Correction only runs when a search finds nothing.** Because search is OR-style, a query with one typo and one real word, like `pyhton tutorial`, still matches documents containing `tutorial`, so it is never corrected and the user sees results that ignore `pyhton`. Correcting only on empty results avoids rewriting queries that already work, at the cost of missing those partial typos. Correcting any unknown word would catch them, but a correctly spelled word that simply doesn't appear in the ~900 questions (like `kubernetes`) would also be "corrected" into some nearby word that does.

### Data pipeline

**Documents are numbered locally.** Stack Overflow question IDs arrive in vote order, not numeric order, but the index relies on increasing IDs. Each document gets its own sequential ID (1, 2, 3...), and the original question ID and link are kept as separate fields.

**Code blocks are removed before indexing.** Multi-line code blocks are full of variable names like `i` and `x`, so they're stripped out and searches match the question's explanation instead. Inline code, like function names in a sentence, is kept.

**Tags are stripped before entities are decoded.** Decoding first would turn `&lt;algorithm&gt;` into `<algorithm>`, which the tag-stripping step would then delete as if it were HTML.

**Well-behaved API client.** The fetcher stops on API errors instead of retrying blindly, waits when the API sends a `backoff` value, stops when there are no more pages, and uses a request timeout.

**Duplicates skipped across pages.** Vote counts can change while paging, so a question can move from one page to the next and appear twice. A set of seen question IDs skips repeats in O(1) per question.

### Web app

**Engine built once at startup.** `app.py` creates one `SearchEngine` when the server starts. Building the index, trie, and term counts takes far longer than answering a query, so doing it per request would rebuild everything on every keystroke.

**Results rendered with `textContent`, not `innerHTML`.** Question titles come from a real website and are HTML-decoded during cleaning, so a title can contain text like `<script>`. Inserting it as text means the browser shows it instead of running it, which prevents cross-site scripting (XSS).

**Data committed with the code.** The ~500 KB dataset is in the repo, so the deployed app starts instantly and doesn't spend API quota every time the server restarts. The content is CC BY-SA, which allows redistribution with attribution.

### Deployment

**Entrypoint set in `pyproject.toml`.** The `[tool.fastapi]` table has `entrypoint = "app:app"`, which tells the `fastapi` CLI (and FastAPI Cloud) where the app lives. Without it, the deploy has to guess which file to run.

**Packages listed explicitly.** `[tool.setuptools]` names `packages = ["search_engine"]` and `py-modules = ["app", "main", "fetch_data"]` instead of relying on auto-discovery. With several top-level folders (`static/`, `tests/`, `search_engine/`), auto-discovery refuses to build because it can't tell which are packages. Listing them makes the build predictable: only the engine package and the three top-level scripts are installed as Python code, while `static/` and the data file are served as plain files.

## Getting started

```bash
git clone https://github.com/WorkLikeBee/Mini-search.git
cd Mini-search
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

- Type a query to search, e.g. `python`
- End a query with `*` for suggestions, e.g. `py*`
- Type `q` to quit

Optional: `python fetch_data.py` downloads a fresh copy of the questions (10 of the API's 300 free daily requests). This replaces the included data, so results may differ from the demo, since vote counts change over time and so do the IDs.

To run the web version locally instead of the command line:

```bash
fastapi dev
```

Then open the address it prints (usually http://127.0.0.1:8000).

Run the tests:

```bash
python -m pytest -v
```

## Project structure

```
Mini-search/
├── search_engine/          # the engine, as a Python package
│   ├── __init__.py         # empty: marks the folder as a package
│   ├── engine.py           # SearchEngine class: builds the index, ranking data, trie, and vocabulary once; search() and suggest() return plain data
│   ├── index.py            # Inverted index and unstemmed vocabulary; AND and OR search with two-pointer intersection and union
│   ├── ranking.py          # Term counts, document lengths, IDF, and ranking by matched-word importance then BM25
│   ├── spelling.py         # Damerau-Levenshtein (OSA) edit distance and spelling correction for the last query word
│   ├── tokenizer.py        # Lowercases text, removes punctuation, splits into words, stems them; combines title and text
│   ├── trie.py             # Trie with insert, limited prefix autocomplete, and multi-word query completion
│   └── trie_node.py        # A single trie node (children and end-of-word marker)
├── tests/
│   ├── test_search_engine.py  # Tokenizer, search, and ranking
│   ├── test_trie.py           # Trie and autocomplete
│   ├── test_spelling.py       # Edit distance and spelling correction
│   └── test_app.py            # Web API routes
├── app.py                  # Web API (FastAPI)
├── static/                 # Search page: index.html, styles.css, scripts.js, icon.png
├── main.py                 # Command-line interface: loads the data and runs the search loop
├── fetch_data.py           # Fetches questions from the Stack Exchange API, cleans them, and saves them as JSON
├── pyproject.toml          # Dependencies, FastAPI entrypoint, and packages to deploy
├── pytest.ini
├── requirements.txt
├── README.md
└── data_stackoverflow.json # ~900 questions, committed so the deployed app has its data
```

## Roadmap

- [x] Make document titles searchable
- [x] Autocomplete the last word of a multi-word query, e.g. `software eng*`
- [x] Cap autocomplete results, stopping the search early once enough words are found
- [x] OR-style search, so documents matching most (not all) query words still appear, ranked lower
- [x] Real data from the Stack Exchange API

Problems found by testing on real data:

- [x] Length normalization (BM25), so long questions don't rank higher just for mentioning more words
- [x] Stemming, so `sort`, `sorted`, and `sorting` match each other
- [x] IDF-weighted match counts, so common words like "in" don't count as much as rare ones
- [x] Filter autocomplete candidates before applying the limit, so valid multi-word suggestions aren't cut off
- [x] Spelling correction with edit distance, so typos like `pyhton*` still find suggestions
- [x] Count swapped letters as one edit (Damerau-Levenshtein), so `pyhton` is 1 edit from `python`
- [x] Break spelling ties by how common a word is, so `gitt` suggests `git` before `gist`
- [x] Correct full searches that find nothing, word by word, and keep the original query in the `/search` response so the page can offer "Search instead for..."
- [ ] Keep programming-language names like `c#`, `c++`, and `.net` as single tokens

Bigger next steps:

- [x] Web API and search page
- [ ] Rewrite the index core in C and benchmark it against Python

## Data attribution

Question data comes from [Stack Overflow](https://stackoverflow.com) via the Stack Exchange API and is licensed under [CC BY-SA](https://creativecommons.org/licenses/by-sa/4.0/). Every search result links to the original question.
