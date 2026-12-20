# Sharp Schur support bounds for complete multipartite graphs: Extending Newton's answer to Kravitz's nonhook Schur question

**Authors:** Haobo Ma, Wenlin Zhang

Extending Newton's answer (24 November 2026, Theorem 4.2) to Kravitz's Schur question (arXiv:2606.10176v2, §1.2, p. 2), we pass from a negative coefficient for each nonhook to simultaneous negative coefficients on one graph. For a complete r-partite graph with nonempty parts, at most r! Schur coefficients indexed by partitions of length r are nonzero. Equality holds exactly when consecutive part sizes in decreasing order differ by at least r. For r ≥ 2 equality gives r!/2 coefficients of each sign, all of absolute value one. On r² vertices, averaging blocks of the odd staircase gives 2^(r−1) distinct indices with explicit signs.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25436754](https://doi.org/10.5281/zenodo.25436754)
- Concept DOI: [https://doi.org/10.5281/zenodo.25436753](https://doi.org/10.5281/zenodo.25436753)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [kravitz-2026-nonhook-chromatic-schur](https://mathesis-omega-research.apps.chrono-ai.fun/papers/kravitz-2026-nonhook-chromatic-schur?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Sharp Schur support bounds for complete multipartite graphs: Extending Newton's answer to Kravitz's nonhook Schur question. Mathesis, version 1. https://doi.org/10.5281/zenodo.25436754

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6028c3dfdeea628cc7422194d942156322b89ece/D5/S3/Combinatorics/Graph/Chromatic/KravitzNonhook/Result.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6028c3dfdeea628cc7422194d942156322b89ece/D5/S3/Combinatorics/Graph/Chromatic/KravitzNonhook/Result.lean) | No public receipt |
| Proposition (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6028c3dfdeea628cc7422194d942156322b89ece/D5/S3/Combinatorics/Graph/Chromatic/KravitzNonhook/Result.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6028c3dfdeea628cc7422194d942156322b89ece/D5/S3/Combinatorics/Graph/Chromatic/KravitzNonhook/Result.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6028c3dfdeea628cc7422194d942156322b89ece/D5/S3/Combinatorics/Graph/Chromatic/KravitzNonhook/Result.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6028c3dfdeea628cc7422194d942156322b89ece/D5/S3/Combinatorics/Graph/Chromatic/KravitzNonhook/Result.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
