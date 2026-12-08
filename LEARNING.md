# My AI Engineering Path
<!-- Managed by the ai-engineering-from-scratch learning skills.
     Repo: https://github.com/rohitg00/ai-engineering-from-scratch -->

## Mission
Ship an AI product. Build goal: not sure yet; to be decided as the path unfolds.

## Placement
- Date: 2026-10-31
- Score: 4/10 (Math & Statistics 1/2, Classical ML 1/2, Deep Learning 0/2, NLP & Transformers 0/2, Applied AI 2/2)
- Entry point: Phase 3: Deep Learning Core
- Pace: ~15 h/week

## Path
| Phase | Name | Status | Est. hours |
|-------|------|--------|------------|
| 0 | Setup & Tooling | Skip | -- |
| 1 | Math Foundations | Review | 23 |
| 2 | ML Fundamentals | Review | 26 |
| 3 | Deep Learning Core | Do | 15 |
| 4 | Computer Vision | Do | 27 |
| 5 | NLP — Foundations to Advanced | Do | 30 |
| 6 | Speech & Audio | Do | 18 |
| 7 | Transformers Deep Dive | Do | 14 |
| 8 | Generative AI | Do | 14 |
| 9 | Reinforcement Learning | Do | 13 |
| 10 | LLMs from Scratch | Do | 26 |
| 11 | LLM Engineering | Do | 19 |
| 12 | Multimodal AI | Do | 65 |
| 13 | Tools & Protocols | Do | 76 |
| 14 | Agent Engineering | Do | 55 |
| 15 | Autonomous Systems | Do | 20 |
| 16 | Multi-Agent & Swarms | Do | 28 |
| 17 | Infrastructure & Production | Do | 34 |
| 18 | Ethics, Safety & Alignment | Do | 31 |
| 19 | Capstone Projects | Do | 620 |
| | **Total (Review + Do)** | | **1154** |

## Progress log
| Date | Lesson | Quiz | Note |
|------|--------|------|------|
| 2026-11-02 | 01-math-foundations/01-linear-algebra-intuition | 3/3 | Strong on dot product, cosine, rotation, rank. LoRA only clicked after plain-language explanation (model = knobs, frozen weights + small patch). Slipped on a sign in a dot product (-0.09) and mixed up A·C vs B·C once. Code in practice/p01-l01/. |
| 2026-11-22 | 01-math-foundations/02-vectors-matrices-operations | 2/2 | Warm-up 2/2. Solid on shape rule, matmul by hand, det/transpose/inverse. Guessed broadcasting a (4,3)+(2,) pads with zeros (it errors). Forgot to add bias in hand layer calc (0.19 vs 0.29). Wrote the matmul shape check unaided. Set up .venv with numpy. Code in practice/p01-l02/. |
| 2026-12-08 | 01-math-foundations/03-matrix-transformations | 2/3 | Taught in the browser lesson screen. Warm-up 1/2 (said identity has distinct diagonal entries). Reads matrices by columns well after column-vector notation was made explicit; called reflection a 'push'; didn't know the minus sign of det = flip. Eigenvalues via trace/det correct. Needed refreshers on unit vectors and on why rotations have no real eigenvector. Raised coordinates to powers instead of scaling the vector by λ^n. Quiz miss: eigendecomposition = 'two rotations'. Code in practice/p01-l03/. |

## Review queue
- 01-math-foundations/03-matrix-transformations: eigendecomposition A = V D V⁻¹ means stretch along eigenvector directions by the eigenvalues (picked 'two rotations' in the quiz).
