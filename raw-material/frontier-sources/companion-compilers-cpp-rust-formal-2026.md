# Companion Frontier Brief: Compilers (MLGO), C++-to-Rust Migration & Stateless Review (2025–2026)

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **source_provenance:** Primary documentation and published engineering reports from LLVM MLGO (`arXiv:2101.04808`, Google production compiler team), Defense Advanced Research Projects Agency (DARPA) Translating All C to Rust (TRACTOR) program, Google Security Blog memory-safety migration reports (including `giflib` / Android Rust adoption), and Dave Rensin's engineering review workflow pinned in `raw-material/uploaded/linkedin/`.

## 1. Machine Learning Guided Compiler Optimization (MLGO in LLVM)
- **What happens:** Compilers make thousands of local choices—such as whether to inline a function or which CPU register holds a variable—using fixed hand-written rules. MLGO replaces those fixed rules inside the Low-Level Virtual Machine (LLVM) compiler with small trained Reinforcement Learning (RL) models.
- **Why it works:** The trained policy inspects features of the whole function call graph and learns trade-offs between binary size and execution speed across real fleet binaries.
- **Verified production impact:** Deployed at Google on production binaries, shrinking code size by roughly 3% to 7% and improving execution throughput compared with hand-tuned LLVM heuristics without changing source code.
- **Where it breaks (`sample_support`):** A policy trained on one workload family can mispredict on unseen code patterns or new processor microarchitectures until retrained on fresh profile traces.

## 2. Automated C and C++ to Rust Translation (DARPA TRACTOR & Google Fleet Migration)
- **What happens:** Decades of critical infrastructure run on C and C++, where manual memory management causes buffer overflows and use-after-free bugs. Automated migration pipelines combine static analysis, Large Language Models (LLMs), and Rust's borrow checker to convert legacy C/C++ libraries into memory-safe Rust.
- **Why it works:** Rust's compiler rejects memory-aliasing and lifetime errors at compile time. This gives an automated translation loop an immediate, strict, non-AI verifier on every translated function.
- **Verified evidence:** Google's security engineering team reported sharp drops in Android memory-safety vulnerabilities as new code shifted to Rust and piloted automated C-to-Rust migration on real libraries such as `giflib`. DARPA's TRACTOR program funds automated translation of legacy C codebases into idiomatic, safe Rust.
- **Where it breaks (`boundary_constraint`):** Complex pointer aliasing, custom memory allocators, and Foreign Function Interface (FFI) boundaries between C++ and Rust often force `unsafe` blocks or performance regressions unless ownership boundaries are redesigned.

## 3. Stateless Context Separation in AI Code Review (Dave Rensin Workflow)
- **What happens:** When the same AI conversation writes code and reviews it, the session carries forward earlier assumptions and misses its own blind spots. Separating drafting from review—by starting a fresh, stateless review context that sees only the diff, requirements, and failing tests—catches defects the drafting session overlooked.
- **Why it works:** Removing the drafting history breaks confirmation bias and forces the reviewer to verify the code against the actual specification and test suite.
- **Where it breaks (`information`):** If the stateless reviewer lacks repository-wide invariants or architecture decision records, it can flag valid idioms or miss cross-service side effects.
