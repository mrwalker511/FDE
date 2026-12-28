# Week 15: Retrieval you can measure

*[Course home](README.md) · Unit 5: Depth · Mon, Apr 5 to Sun, Apr 11 · Previous: [Week 14](week-14.md) · Next: [Week 16](week-16.md)*

**Goal:** a hybrid search over payer policies with a hand-labeled question set, and a table that shows which retrieval choices actually helped.

**Pace:** about a week, at your own pace. Each step is tagged short, medium or long so you can plan; there is no time limit.

## Steps

Do the steps in order. Tick a box when its **Done when** line is true. Commands assume the folders from [setup](../README.md#start-here): `~/code/FDE`, `~/code/fde-starter` and `~/fde-notes`.

### Part 1: learn and start

- [ ] **1. Read the lesson** (short)  
  Read the [lesson](#lesson-retrieval-is-a-search-problem-so-measure-it-like-one) below.  
  **Done when:** you can say what recall@5 and MRR each tell you, and why hybrid search fuses ranks instead of scores.

- [ ] **2. Do coding problem 9** (medium)  
  Work through [problem 9: hybrid search and how to measure it](../interview-prep/coding/09_hybrid_search/README.md), one stage at a time:

  ```bash
  cd ~/code/FDE/interview-prep/coding
  uv run --with pytest pytest 09_hybrid_search -k stage1
  ```

  **Done when:** all four stages pass, and you can say which question each search method missed and why.

### Part 2: build

- [ ] **3. Write a small policy library** (medium)  
  Start a project for the [Kestrel Valley Health](../discovery/mock-customer/README.md) prior authorization team from [design drill 1](../interview-prep/system-design/01-payer-policy-rag.md):

  ```bash
  ~/code/fde-starter/scripts/new-engagement.sh ~/code/policy_search "Kestrel Valley Health"
  cd ~/code/policy_search && make install && mkdir -p data/policies
  ```

  Write about 40 short imaging policies for three fictional payers, as Markdown with headings: what each requires before an MRI or CT, by procedure code. Claude can draft them; you read and fix every one. Use real CPT code numbers where you need them, but make up every rule, and put a synthetic data banner at the top of the folder's README. Then chunk them with your [problem 4 chunker](../interview-prep/coding/04_chunker/README.md) so each chunk keeps its heading and exact offsets.  
  **Done when:** the policies are written and reviewed, and every chunk's text is an exact slice of its file.

- [ ] **4. Label 30 questions by hand** (long)  
  Write 30 questions a specialist would ask, and for each one list the chunk IDs that answer it. Mix them on purpose: ten that name a procedure code, ten that use a different word than the policy does ("prior auth" for "precertification"), five that need two chunks, and five the library can't answer. Label them yourself, not with a model, so the labels don't share the model's blind spots. Hold out 10 questions, chosen at random, and don't look at their results until step 6.  
  **Done when:** `data/questions.jsonl` has 30 labeled questions, 10 of them marked held out.

### Part 3: the main build

- [ ] **5. Build hybrid search and measure it** (long)  
  Build BM25 and vector search over the chunks, fuse them with reciprocal rank fusion, and report recall@5 and MRR for each method on the 20 development questions. For embeddings, Anthropic points to Voyage AI's models ([Embeddings](https://platform.claude.com/docs/en/build-with-claude/embeddings)). Voyage AI is now part of MongoDB, so its API needs a MongoDB Atlas account and model API key, and it bills per token after a free allowance ([Voyage pricing](https://www.mongodb.com/docs/voyageai/management/billing/)). If you'd rather not, use a small open embedding model that runs locally, such as Voyage's open-weight `voyage-4-nano`, and say which in the README.  
  **Done when:** the README has one row each for BM25, vectors and hybrid, with recall@5 and MRR, and one line on what the hybrid fixed and what it didn't.

- [ ] **6. Add context to each chunk, then run the held-out set** (medium)  
  Try the idea behind Anthropic's [contextual retrieval](https://www.anthropic.com/engineering/contextual-retrieval): give each chunk the context it lost when it was cut out. Start with the cheap version, putting the payer, the policy title and the section heading in front of each chunk before it's indexed. If that helps, try Anthropic's version, where Claude writes one or two sentences of context per chunk; that's one small billed call per chunk, and the write-up uses prompt caching to keep it cheap. Measure each on the development set, pick the best, then run the 10 held-out questions once.  
  **Done when:** the README's table has a row for each version you tried, plus the held-out result for the one you picked, and says whether the held-out result matched the development set.

### Practice engagement

- [ ] **7. Ask Rosa how she finds a payer's rules** (short)  
  Role-play [Rosa Delgado](../discovery/mock-customer/personas.md) and ask how she finds a payer's current policy for an imaging code, and what she does when that fails. Compare her answer with the policy search you built this week.  
  **Done when:** your field note has her answer and one thing a better search would need.

### Wrap-up

- [ ] **8. Review the week:** answer the [self-check](#self-check), write this week's field note, tick the boxes. Then, for [spaced review](how-this-course-teaches.md#2-spaced-review), answer one question from [week 14](week-14.md#self-check) and [week 12](week-12.md#self-check) without looking.

### Optional: interview rep

- [ ] **9.** Redo [design drill 1: payer policy retrieval](../interview-prep/system-design/01-payer-policy-rag.md) cold, then compare your answer with the one you gave in week 6.

## Lesson: retrieval is a search problem, so measure it like one

*Background for the steps above. Read it in step 1.*

### Measure retrieval on its own

A retrieval-augmented generation (RAG) system has two parts that fail in different ways. If the right passage never reaches the model, no prompt fixes the answer. So measure retrieval separately, before you look at generated answers, with two numbers:

- **Recall@k:** the share of the relevant chunks that appear in the top k. It answers "did the right text reach the model at all?"
- **Mean reciprocal rank (MRR):** the average of 1 over the rank of the first relevant chunk. It answers "how high did it come?", which matters when you send the model only a few chunks.

Both need a labeled set: questions, each with the chunks that answer it. That set is the ground truth, as in week 6, so the same rules apply. Label it yourself, include questions with no answer, and hold some out so you don't tune to the questions you've seen.

### Chunking

A chunk is the unit you retrieve. Two choices matter most. Keep each chunk an exact slice of its source, so every citation can point to the exact text (that's what [coding problem 4](../interview-prep/coding/04_chunker/README.md) practices). And keep the heading it came from, because a chunk that says "requires six weeks of conservative therapy" means nothing without knowing which payer and procedure it's under.

### Keyword search, vector search, and both

**BM25** scores a document by how often it contains the query's terms, weighted so rare terms count more and long documents don't win just for being long ([Robertson and Zaragoza](https://www.staff.city.ac.uk/~sbrp622/papers/foundations_bm25_review.pdf)). It finds exact codes and names, and misses synonyms.

**Vector search** turns the query and each chunk into embeddings, lists of numbers where similar meanings land close together, and ranks by similarity. It finds synonyms, and has little to go on for an exact code.

**Hybrid search** runs both and fuses the rankings. Reciprocal rank fusion gives each chunk `1 / (k + rank)` from each list and adds them up, with `k = 60` in the original paper ([Cormack, Clarke and Büttcher, 2009](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf)). It fuses ranks, not scores, because a BM25 score and a cosine similarity are on different scales.

### What Anthropic measured

Anthropic's contextual retrieval write-up reports, on its own test sets, the share of relevant chunks missing from the top 20 results, which is 1 minus recall@20 ([Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval)):

| Setup, as reported | Failed retrievals in the top 20 |
|---|---|
| Embeddings alone | 5.7% |
| Contextual embeddings | 3.7% |
| Contextual embeddings and contextual BM25 | 2.9% |
| Both, plus a reranker | 1.9% |

"Contextual" means each chunk was given a short explanation of where it sits in its document, written by Claude, before it was indexed. A reranker is a second model that re-scores the top results. Treat these as reported results on other data: they say what's worth trying, and your own labeled set says whether it works here.

### Worked example: reading problem 9's results

Problem 9's six questions show both failure modes in data small enough to check by hand:

| Method | Recall@3 | MRR | What it missed |
|---|---|---|---|
| BM25 | 4 of 6 | 0.67 | "prior auth for a back MRI" (the policy says "precertification") and "how long do I have to file a claim" (it matched "claim" in the wrong policy) |
| Vectors (toy embedding) | 5 of 6 | 0.72 | "27447", a bare procedure code the embedding knows nothing about |
| Hybrid, RRF with k = 60 | 6 of 6 | 0.83 | Nothing in the top 3, though two answers came second, not first |

Read it the way you'd read an eval: each method fails on a different kind of question, so fusing them fixes both, and the MRR shows there's still room for a reranker. Six questions prove nothing statistically. They show you what to label more of, which is the point of the 30 you write in step 4.

## Self-check

1. Your RAG system gives wrong answers. How do you tell whether retrieval or generation is at fault?

    <details><summary>Answer</summary>

    Measure retrieval on its own with a labeled set: if recall@k is low, the right text isn't reaching the model and no prompt will fix it. If recall is high and answers are still wrong, look at generation.

    </details>

2. Why fuse BM25 and vector results by rank instead of adding their scores?

    <details><summary>Answer</summary>

    The two scores are on different scales: BM25 can be any positive number, and cosine similarity runs from -1 to 1. Ranks are comparable across methods, so reciprocal rank fusion needs no tuning to combine them.

    </details>

3. Which kind of question does vector search miss that BM25 finds, and the other way round?

    <details><summary>Answer</summary>

    Vector search can miss exact identifiers such as procedure codes or names, which embeddings don't represent well. BM25 misses synonyms and paraphrases, such as "prior auth" for "precertification".

    </details>

4. Why write the labeled questions yourself, and why hold some out?

    <details><summary>Answer</summary>

    A model labeling its own retrieval shares its blind spots, so it would grade itself kindly. Holding questions out keeps one honest measurement for the end, after you've tuned choices on the rest.

    </details>

5. Anthropic reports that contextual embeddings cut failed retrievals from 5.7% to 3.7%. What do you do with that number on an engagement?

    <details><summary>Answer</summary>

    Treat it as a reported result on someone else's data, which makes the method worth trying. Then measure it on the customer's own labeled questions and keep it only if it helps there, weighed against the cost of generating context for every chunk.

    </details>

Next: [Week 16: cloud and infrastructure as code](week-16.md)
