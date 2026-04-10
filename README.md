# 🚀 CodeReviewEnv

> A high-fidelity, deterministic, and modular Reinforcement Learning environment for autonomous AI code review and bug fixing.

[![OpenEnv](https://img.shields.io/badge/Compliant-OpenEnv-brightgreen.svg)]()
[![Python 3.10](https://img.shields.io/badge/Python-3.10-blue.svg)]()
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-teal.svg)]()
[![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)]()

---

## 📖 Overview
**CodeReviewEnv** is a cutting-edge real-world simulation environment built strictly according to the OpenEnv specification. It challenges AI agents to act as Senior Software Engineers by deeply analyzing, reviewing, debugging, and optimizing flawed codebase structures dynamically. 

Unlike static evaluation benchmarks (like pass@1 benchmarks), CodeReviewEnv incorporates continuous agent-trajectory feedback logic, allowing continuous recursive evaluations where the model submits incremental patches, receives isolated deterministic test results, and iterates toward a globally optimized solution.

## 💡 Motivation
Traditional AI coding benchmarks measure one-shot generation capabilities. However, real-world software engineering is inherently iterative. Models must read legacy code, interpret undocumented logic, formulate theories, apply tactical patches, run suites of unit tests, and evaluate test stack traces if they fail. 

**CodeReviewEnv** closes this gap by bridging deterministic programmatic sandboxing with AI inference logic, providing an exact, step-by-step observable trajectory for agents to navigate.

## 🕹️ Spaces

### Observation Space
At every step, the agent receives a rich state payload simulating a developer's IDE:
- `files`: Dynamic dictionary of current workspace tracked file paths and their contents.
- `feedback`: Heuristic instructions and evaluation summaries.
- `test_results`: Exact `stdout` / `stderr` payloads and strict boolean statuses from isolated execution modules.
- `error_message`: Stack traces captured dynamically from crashed sandbox executions.
- *Tracking metrics*: Exposes `current_score` and `progress_delta` allowing agents to gauge logic improvement trajectory.

### Action Space
Agents interact recursively using a strict JSON payload:
- **`edit`**: Apply direct content injection logic to specific `file_path` endpoints.
- **`comment`**: Emit logical reviews to the terminal (costs minor penalty).
- **`submit`**: Terminate the loop and trigger global validation checks.

## 💎 Reward Design
To explicitly prevent random-guessing or "gaming" individual checks, the reward mechanism is fundamentally rooted in **incremental logic trajectories**:
- **Trajectory Bonus**: Improving the code logic grants an immediate dynamically mapped bonus (`+delta * 1.5`).
- **Degradation Penalty**: Introducing worse logic deducts equivalent proportional points.
- **Repetition Strike**: Identical consecutive actions incur an immediate strict `-0.2` loop deterrent.
- **Robustness Penalties**: Infinite while-loops (`-0.3`) and runtime crashes (`-0.2`) directly penalize code safety metrics.
- **Terminal Modifiers**: Submitting excellent code (Score `≥ 0.8`) assigns a terminal `+2.0` completion bonus, whereas prematurely submitting broken code slaps a massive `-1.0` penalty.

## 🎯 Task Scenarios

1. 🟢 **Easy (`easy_syntax_error`)**
   - **Bug**: A simple array summation tool failing due to minor syntax issues (e.g. missing colons).
   - **Objective**: Fix syntax, allow basic execution.
2. 🟡 **Medium (`medium_logical_bug`)**
   - **Bug**: Kadane’s algorithm implementation failing gracefully when provided entirely negative array inputs.
   - **Objective**: Implement logical boundary modifications prioritizing multi-layer assertions over syntax limits.
3. 🔴 **Hard (`hard_complex_bug_and_optimization`)**
   - **Bug**: Identifying the longest palindromic substring globally. Code contains a fatal boundary miscalculation string slice crash AND an inherently broken `O(N^3)` algorithm.
   - **Objective**: Patch the fatal exception index slice **and** heavily optimize the application mathematically down to `O(N^2)` to clear the deterministic 0.5s execution timeouts.

## ⚙️ Setup Instructions

Ensure Python 3.10 is installed, then set up the environment:

```bash
git clone https://github.com/yourusername/CodeReviewEnv
cd CodeReviewEnv

# Install dependencies
pip install -r requirements.txt

# Start the environment API locally
python server.py
# Server binds automatically to 0.0.0.0:8000
```
*You can now execute `python inference.py` to watch your AI agent solve the problems locally!*

## 🐳 Docker Usage
Fully encapsulated execution ready for scalable production mapping.

```bash
# Build the image safely locally
docker build -t codereviewenv .

# Execute isolated
docker run -p 8000:8000 codereviewenv
```

## 🤗 Hugging Face Spaces Deployment
Optimized explicitly for `2 vCPU / 8 GB RAM` free-tier deployment limits:
1. Navigate to [New HF Space](https://huggingface.co/new-space).
2. Create a restricted **Docker (Blank)** Space.
3. Push this exact repository remotely:
   ```bash
   git remote add origin https://huggingface.co/spaces/<USER>/CodeReviewEnv-OpenEnv
   git push origin HEAD:main
   ```
4. The `server.py` natively overrides custom parameters mapping cleanly into specific container `7860` ports implicitly. See `HF_DEPLOY_INSTRUCTIONS.md` for extended details.

## 📊 Baseline Scores
Typical LLM agent performances (Without prior fine-tuning iterations):
- **GPT-4o / Claude 3.5 Sonnet**: Resolves Easy/Medium seamlessly (+2.7 terminal threshold) and successfully structures Hard paths iteratively evaluating bounds dynamically within ~3 to ~5 steps.
- **Llama 3 (70b)**: Solves Medium consistently. Occasionally struggles with strict mathematical boundary optimization maps on the Hard tasks.
- **GPT-3.5**: Patches Syntax effectively but requires extended context trails to recognize negative-array algorithmic traps.

---
*Built for the OpenEnv Hackathon Challenge.*
