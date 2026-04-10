# CodeReviewEnv - Hugging Face Spaces Deployment Guide

Your environment is strictly modular and deeply optimized to fit within Hugging Face Spaces Docker container requirements perfectly matching limited boundaries like `2 vCPUs` and `8 GB RAM` structures dynamically.

## Step 1: Initialize the Space Resource
1. Navigate to your [Hugging Face Spaces Page](https://huggingface.co/new-space).
2. Enter a **Space Name** (e.g., `CodeReviewEnv-OpenEnv`).
3. Under **Select the Space SDK**, select **Docker** > **Blank**.
4. Set the **Space Hardware** to the standard lightweight tier (Free Tier: `2 vCPU / 16GB RAM`, or any small compute).
5. Ensure the space is public or protected as desired and click **Create Space**.

## Step 2: Push Your Code
Hugging Face provides a Git repository endpoint. Push your local `H3.Hack` structure directly up to that repository exactly as formatted locally.

```bash
cd /e/meta/H3.Hack
git init
git add .
git commit -m "Initializing OpenEnv HF Space payload"
git remote add origin https://huggingface.co/spaces/<YOUR_USERNAME>/CodeReviewEnv-OpenEnv
# Use your huggingface token to authenticate when prompted
git push origin HEAD:main
```

## Step 3: Automatically Building Variables
The Hugging Face automated Docker pipeline will immediately ingest your `Dockerfile` automatically scaling:

1. **Routing Verification**: Hugging Face dynamically queries `/` endpoints looking for alive signals. Your finalized `server.py` implements a custom root `/` signal.
2. **Port Configuration**: Your `Dockerfile` exposes `8000` via Uvicorn bindings, but Hugging Face spaces forcefully tunnel applications onto container `7860`. `server.py` natively overrides explicit parameters fetching dynamically via `os.environ.get("PORT", 7860)`. **No strict alterations are required.**

## Step 4: Connecting the Inference Loop
Once the environment boots fully into `Running` mode, you can immediately bind `inference.py` directly by mapping your endpoints:

```bash
# Example local execution connecting remotely
export API_BASE_URL="https://api.openai.com/v1"
export MODEL_NAME="gpt-4"
export HF_TOKEN="your_valid_key"

python inference.py
```
*Note: Due to OpenEnv state dynamics in standard free spaces, concurrency is not sandboxed individually per user; multiple async runs will override the isolated generic python pipeline dict. Dedicated sessions are required for vast distributed tests.*
