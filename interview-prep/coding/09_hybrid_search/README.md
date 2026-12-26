# Problem 9: hybrid search and how to measure it

*Part of the [coding set](../README.md)* · 50 minutes · The retrieval half of a RAG system, built from scratch so you can explain every number. Used in [week 15](../../../course/week-15.md).

`policy_data.py` holds eight synthetic payer policy snippets, a toy embedding, and six labeled questions. Write your code in `hybrid.py`, one stage at a time:

```bash
pytest 09_hybrid_search -k stage1
```

## Why two kinds of search

Keyword search matches the words you typed, so it finds an exact procedure code but misses a synonym. Vector search matches meaning, so it finds "prior auth" in a policy that says "precertification" but has nothing to go on for a bare code like `27447`. Anthropic's retrieval tests found that adding keyword (BM25) search to embeddings cut failed retrievals, and that combining both with a reranker cut them the most ([Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval), reported for their own test sets). This problem lets you see both failure modes in data small enough to check by hand.

The embedding here is a toy: it counts words from eight hand-picked concepts. A real system calls an embedding model. Anthropic doesn't make one and points to Voyage AI's models ([Embeddings](https://platform.claude.com/docs/en/build-with-claude/embeddings)).

## Stages

1. **`tokenize(text)`** lowercases and returns the runs of letters and digits. **`bm25_rank(query, docs, k1=1.5, b=0.75)`** scores every document and returns the IDs of those that score above 0, best first, ties by ID. For each query term that appears in the collection:

   ```text
   idf   = ln(1 + (N - df + 0.5) / (df + 0.5))
   score += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * doc_length / average_length))
   ```

   `N` is the number of documents, `df` how many contain the term, and `tf` how often it appears in this one. This is BM25 as described by Robertson and Zaragoza ([The Probabilistic Relevance Framework](https://www.staff.city.ac.uk/~sbrp622/papers/foundations_bm25_review.pdf)), with the `1 +` inside the log that Lucene uses so a common word never scores below zero ([Lucene BM25Similarity](https://lucene.apache.org/core/9_0_0/core/org/apache/lucene/search/similarities/BM25Similarity.html)). The `(k1 + 1)` factor only scales scores and doesn't change the order. The paper calls `k1` between 1.2 and 2 and `b` between 0.5 and 0.8 reasonable in many cases; Lucene's defaults are 1.2 and 0.75.
2. **`cosine(a, b)`** returns cosine similarity, and 0 when either vector is all zeros. **`vector_rank(query, docs)`** embeds the query and each document with `data.embed` and returns the IDs with similarity above 0, best first, ties by ID.
3. **`rrf(rankings, k=60)`** fuses ranked lists with reciprocal rank fusion: every document gets `1 / (k + rank)` from each list it appears in, ranks counted from 1. Best first, ties by ID. The method and the `k = 60` default come from Cormack, Clarke and Büttcher ([SIGIR 2009](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf)). **`hybrid_rank(query, docs)`** fuses the BM25 and vector rankings.
4. **`recall_at_k(ranked, relevant, k)`** is the share of relevant documents found in the top `k` (raise `ValueError` for an empty relevant set). **`reciprocal_rank(ranked, relevant)`** is 1 over the rank of the first relevant document, or 0. **`evaluate(rank, eval_set, docs, k=3)`** averages both over the labeled questions, as `{"recall@3": ..., "mrr": ...}`. The last test checks that hybrid search beats either one alone on this set.

## What the interviewer is watching

- Could you explain what `k1` and `b` do? (`k1` limits how much repeating a word helps; `b` controls how much a long document is penalized.)
- Did you notice BM25 matched filler words like "a" and "for"? What would you do about it?
- Why fuse ranks instead of adding the two scores? (BM25 scores and cosine similarities are on different scales; ranks aren't.)
- Six labeled questions is far too few to trust. How many would you want, and who would label them?
- Did you say which metric matters for the product? Recall@k says whether the right policy reached the model at all; MRR says how high it ranked.

Reference answer: `../solutions/hybrid.py`.
