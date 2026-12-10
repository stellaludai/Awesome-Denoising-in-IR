# Awesome Denoising in IR

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![arXiv](https://img.shields.io/badge/arXiv-2605.00505-b31b1b.svg)](https://arxiv.org/abs/2605.00505)
[![SIGIR 2026](https://img.shields.io/badge/SIGIR-2026-blue.svg)](https://doi.org/10.1145/3805712.3808544)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](#contributing)

A reading list on **denoising in information retrieval when the reader is an LLM**: where noise enters a RAG or agentic-search pipeline, and how it is stopped at each stage, from indexing to closed-loop training.

The list accompanies our SIGIR 2026 perspective paper and follows its taxonomy:

> **LLM-Oriented Information Retrieval: A Denoising-First Perspective**<br>
> Lu Dai, Liang Sun, Fanpu Cao, Ziyang Rao, Cehao Yang, Hao Liu, Hui Xiong. SIGIR 2026.<br>
> [arXiv](https://arxiv.org/abs/2605.00505) · [ACM DL](https://doi.org/10.1145/3805712.3808544) · [BibTeX](#citation)

**{{TOTAL}} papers**: {{IN_PAPER}} discussed in the paper and {{ADDED}} added since, marked 🆕. Last updated {{UPDATED}}.

## Why denoising first

A search engine hands its results to a person, and a person skips what is irrelevant. An LLM cannot skim: whatever is retrieved lands in its context and competes for attention. The paper argues that for retrieval that feeds LLMs, the main bottleneck is shifting from finding documents to **denoising**: making the usable evidence inside a limited context window as dense and as verifiable as possible.

<p align="center"><img src="assets/fig2_noise_experiment.png" width="78%" alt="Exact match on Natural Questions against the share of gold passages in the context, and against the position of the gold passage"></p>

A small controlled experiment from the paper (LLaMA-2-7B-Chat, 500 Natural Questions items, passages retrieved by DPR) shows the scale. With no retrieval the model scores 23.6% exact match. One gold passage together with nine retrieved passages that are not gold gives 22.2–26.6%, so retrieval buys almost nothing. In the figure, where the gold passage sits changes the score by about 4 points, while the noise around it costs about 20. This is one model on one dataset: it indicates the size of the effect and is not a benchmark.

The paper reads the history of IR as a sequence of dominant bottlenecks, the last of which is the one this list is about:

<p align="center"><img src="assets/fig1_challenge_shift.png" width="88%" alt="Four eras of information retrieval: inaccessible, undiscoverable, misaligned, unverifiable"></p>

## How the list is organized

Noise enters at three places: the corpus, the retriever, and the step that builds the prompt. The first three stages of the taxonomy follow these entry points (indexing, retrieval, context assembly). Verification and the closed loop come after them: one checks whether retrieval helped and feeds that back, the other controls and trains multi-turn search. Four application settings follow, where the noise is carried from one stage into the next.

<p align="center"><img src="assets/fig3_taxonomy.png" width="92%" alt="Taxonomy: controlled indexing, robust retrieval, context assembly, retrieval verification, closed-loop training"></p>

- Each subsection names the section of the paper it follows.
- Entries are listed newest first. A work has one primary subsection; a few are cross-referenced from a second one.
- 🆕 marks a work that is not in the paper. These were added to cover what appeared after the paper was finalized and what the paper had no room for.
- The one-line descriptions are ours, written from each paper's abstract. If one misrepresents your work, please tell us.
- A venue is given when a proceedings record or the authors' arXiv comment confirms it; otherwise the entry says arXiv.
