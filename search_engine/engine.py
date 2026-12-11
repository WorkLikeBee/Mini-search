from search_engine.index import build_index, search_query_any, build_vocab
from search_engine.ranking import build_term_counts, rank_results, build_doc_lengths
from search_engine.trie import Trie, complete_query
from search_engine.tokenizer import tokenize
from search_engine.spelling import correct_query, best_correction

class SearchEngine:
    def __init__(self, documents):
        self.index = build_index(documents)
        self.vocabs = build_vocab(documents)
        self.term_counts = build_term_counts(documents)
        self.docs_length = build_doc_lengths(self.term_counts)
        self.average_docs_length = sum(self.docs_length.values()) / len(self.docs_length)
        self.id_to_doc = {doc["id"]: (doc["title"], doc.get("link")) for doc in documents}
        self.total_docs = len(documents)
        self.trie = Trie()
        for token in self.vocabs:
            self.trie.insert(token)

    def search(self, query, limit=10):
        matches = search_query_any(query, self.index)
        results = rank_results(matches, query, self.term_counts, self.index, self.total_docs, self.docs_length, self.average_docs_length)
        ret = []

        for doc_id in results[:limit]:
            ret.append({
                "id": doc_id,
                "title": self.id_to_doc[doc_id][0],
                "link": self.id_to_doc[doc_id][1]
            })

        return ret

    def correct_search(self, query):
        tokens = tokenize(query, False)
        best_query = []
        for word in tokens:
            word = best_correction(word, self.vocabs, self.index)
            best_query.append(word)

        corrected_query = " ".join(best_query)
        if best_query == tokens:
            return None
        else:
            return corrected_query

    def suggest(self, query, limit=10):
        suggestions = complete_query(query, self.trie, self.index, limit=limit)
        if suggestions:
            return {
                "suggestions": suggestions,
                "corrected": False
            }
        corrections = correct_query(query, self.vocabs, self.index, limit=limit)

        return {
            "suggestions": corrections,
            "corrected": True
        }
