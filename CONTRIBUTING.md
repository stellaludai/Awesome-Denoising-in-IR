# Contributing

Additions and corrections are welcome, including from authors of listed papers.

## What belongs here

- The work is about retrieval or context that feeds an LLM (RAG, agentic search, context engineering, agent memory), or it is direct evidence about how noise in context affects LLMs.
- Its main contribution addresses one of the noise types in the taxonomy: what enters the index, what is retrieved, how the prompt is assembled, how the result is verified, or how the loop is controlled and trained.
- It is publicly available (a published paper, a preprint, or a widely used open-source system with documentation).

A work gets one primary subsection. If it clearly spans two, add the second one under `also`.

## The quick way

Open an issue with the "Suggest a paper" form: the link, the subsection, and one sentence on which noise it addresses.

## The pull-request way

1. Add an entry to `data/papers.toml`:

   ```toml
   [[paper]]
   name = "ShortName"            # optional: the method, system or benchmark name
   title = "Exact title of the paper"
   url = "https://arxiv.org/abs/2601.00001"
   venue = "arXiv"               # a venue only once acceptance is confirmed, e.g. "ACL"
   year = 2026
   section = "assembly/compression"   # group/id from data/taxonomy.toml
   in_paper = false
   summary = "One factual sentence, 25 words at most, no superlatives."
   code = ""                     # optional
   added = "2026-12-10"
   ```

2. Run `python3 scripts/build_readme.py` (Python 3.11 or later, standard library only). It checks the entry and rewrites `README.md`.
3. Commit both files and open the pull request.

`README.md` is generated. Please do not edit it by hand.

## Corrections

If a paper is in the wrong subsection, described inaccurately, or has since been published at a venue, open an issue or a pull request. For placement changes, say in one sentence why the other subsection fits better.
