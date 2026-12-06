# SDC GUILD GLORY BOT — Web Dashboard

A mobile-friendly Flask dashboard starter for free-tier deployment.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`.

## Deploy on Render (free tier)
1. Create a GitHub repository and upload these project files.
2. Sign in at https://render.com/ and choose **New + → Web Service**.
3. Connect the GitHub repository.
4. Render detects `render.yaml`; use the Python runtime and the provided build/start commands.
5. Deploy. Render will provide a public `onrender.com` URL. Free services may sleep when idle.

## Important limitation
This is a dashboard starter, not a conversion or execution of the uploaded game-bot archive. The supplied archive contains obfuscated Python launchers and Android ARM64 compiled `.so` modules. Those modules are not verified for Linux cloud hosting. Do not upload account passwords, tokens, or other secrets to the demo dashboard. Only integrate source code you own and are authorized to run, after reviewing it and confirming compatibility.
