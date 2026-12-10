## Failure signatures and recipes

Adapted from Table 1 of the paper. Each row is one application setting: how the failure looks, a concrete example, and what each stage can do about it.

| Setting | Failure signature | Example | Recipes by stage |
|---|---|---|---|
| **Coding agents** | Hard distractors (near-duplicate files and symbols); an early mistake locks in a wrong plan; stale code in the index. *Symptom: a plausible patch on the wrong target.* | The failing test points to `src/core/parser.py`. Retrieval ranks `src/legacy/parser.py` higher. The agent patches the legacy file and the tests still fail. | **Indexing:** syntax-aware repository indexing. **Retrieval:** BM25 + dense + symbol-aware retrieval; hard-negative reranking. **Assembly:** de-duplicate clones; minimal evidence (failing trace + call graph). **Verification:** sandbox tests; reject mis-targeted patches. **Loop:** train with distracting counterexamples. |
| **Long-term memory assistants** | Memory-store pollution; temporal drift; stale-state conflict across memories. *Symptom: the reply reflects an outdated preference or profile.* | 2024-03: "I live in Boston." 2024-06: "I moved to Seattle." Later: "recommend food near me" returns Boston suggestions. | **Indexing:** time-aware indexing; memory consolidation. **Retrieval:** recency-aware reranking; time-range filtering and query expansion. **Verification:** state-consistency check (detect contradictions; ask or abstain). |
| **Deep research** | Sub-query drift; evidence dilution; attribution gap. *Symptom: confident claims with weak or irrelevant citations.* | "Compare PFAS regulations US vs EU (2025)." Sub-queries drift to general health effects, and the report claims PFAS are "banned globally", citing an unrelated blog snippet. | **Retrieval:** sub-query anchoring; novelty and duplicate filter. **Assembly:** claim-level evidence packing (cite by claim). **Verification:** entailment check between each claim and its cited spans. **Loop:** RL-trained search policies that optimize evidence density. |
| **Multimodal understanding** | Event sparsity in long contexts; weak timestamp grounding. *Symptom: the key moment is missed or the timestamp is hallucinated.* | A 45-minute lecture video: "When is Theorem 2 stated?" Retrieval matches a subtitle at 02:10. The ground truth is 37:48. | **Indexing:** multimodal segment indexing. **Retrieval:** dual-channel retrieval; fine-grained temporal reranking. **Assembly:** event-centric segment pooling and keyframe selection. **Verification:** timestamp verification loop and re-query. |

## Differences from the paper

The list follows the paper's taxonomy. It differs in three ways.

**Additions.** Works marked 🆕 are not in the paper. Most appeared after it was finalized; some are earlier works the paper had no room for. Three subsections have no counterpart in the paper's taxonomy figure and collect what its introduction and Section 2 cite: *Evidence that noise hurts*, *Surveys and perspectives* and *Milestones of the earlier eras*.

**Placement.** The taxonomy figure in the paper lists a few works under more than one concept, or under a concept that fits less well than a neighbouring one. Here every work has one primary subsection:

- **Self-RAG** is under *Loop orchestration*, since it decides when to retrieve, with a cross-reference from *Fine-grained attribution*. The figure has it under Self-evolution.
- **HippoRAG** is listed once, under *Structure-aware indexing*. The figure also has it under Self-evolution.
- **Contriever** is a retriever-training method and moved from Hybrid retrieval to *Distractor-aware retriever training*.
- **Adaptive-RAG** chooses a retrieval strategy by query complexity and moved from Selection and pruning to *Hybrid retrieval and routing*.
- **RbFT** fine-tunes the generator to tolerate defective retrieval and moved from Distractor-aware retriever training to *End-to-end policy learning*.
- **Tok-RAG** weighs retrieved text against parametric knowledge token by token and moved from Context compression to *Knowledge conflict resolution*.
- **"Large Language Models Can Be Easily Distracted by Irrelevant Context"** is an analysis and moved from Layout optimization to *Evidence that noise hurts*.
- **RGB** is listed once, under *Utility evaluation*. The figure also has it under Conflict resolution.
- **SafeRAG** is a security benchmark and moved from Utility evaluation to *Retrieval safety auditing*.
- Prompt-injection and poisoning work that the paper also mentions under loop orchestration (StruQ, PoisonedRAG, "Machine Against the RAG") is listed under *Retrieval safety auditing* only.
- A few of the paper's references whose subject lies outside retrieval for LLMs, such as a general reinforcement-learning algorithm and a textbook, are not listed.

**Names.** Two subsections are renamed to say what they now contain: *Hybrid retrieval* became *Hybrid retrieval and routing*, and *Layout optimization* became *Layout and position bias*.

If you think a placement is wrong, please [open an issue](../../issues).

## Topics without a slot yet

Collecting recent work for this list turned up several lines of research that the taxonomy does not separate. For now they sit in the nearest subsection:

| Topic | Where it is filed now |
|---|---|
| Context management for long-running agents (folding, masking, compaction) | Context compression; Self-evolution |
| Retrieval built for agent readers (retrievers and interfaces trained on agent queries and trajectories) | Distractor-aware retriever training; End-to-end policy learning |
| Sufficiency, stopping and over-search control | Selection and pruning; Loop orchestration |
| Admission control at indexing time against poisoned or injected documents | Quality filtering and canonicalization; Retrieval safety auditing |
| Trajectory-level error attribution in agentic search and deep research | Utility evaluation; Deep research |
| Manipulation of search agents and generative engines | Retrieval safety auditing |

Some of these may get their own subsection in a later version. Opinions are welcome in the issues.

## Contributing

Suggestions and corrections are welcome, also from authors of listed papers. The quick way is the "Suggest a paper" issue form. For a pull request, add an entry to `data/papers.toml` and run `python3 scripts/build_readme.py`; `README.md` is generated from the data. Details and the inclusion criteria are in [CONTRIBUTING.md](CONTRIBUTING.md).

## Citation

If the list or the taxonomy is useful in your work, please cite the paper:

```bibtex
@inproceedings{dai2026llmir,
  title     = {LLM-Oriented Information Retrieval: A Denoising-First Perspective},
  author    = {Dai, Lu and Sun, Liang and Cao, Fanpu and Rao, Ziyang and Yang, Cehao and Liu, Hao and Xiong, Hui},
  booktitle = {Proceedings of the 49th International ACM SIGIR Conference on Research and Development in Information Retrieval (SIGIR '26)},
  pages     = {2644--2659},
  year      = {2026},
  doi       = {10.1145/3805712.3808544}
}
```

## License

The scripts are released under the [MIT License](LICENSE). The figures come from the paper, which is published under CC BY 4.0.
