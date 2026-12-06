---
title: GenAI Chatbot
sdk: streamlit cloud
app_port: 7860
---
# Assignment 39: GenAI App Deployment

Learning reference. Follow the course's independent-work submission rules.

## Local test (Windows PowerShell)

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Enter a Hugging Face token with inference permissions in the sidebar. Alternatively set HF_TOKEN in the environment. Never commit a token. The example model may require a different available inference provider/model or paid quota; select an available chat model if necessary.

## Task 1: Streamlit Community Cloud
Push the project files to a GitHub repository (exclude secrets and virtual environments). Open https://share.streamlit.io/ and create an app from the repository, selecting app.py. Set HF_TOKEN in advanced secrets if appropriate, or use the sidebar token input. Test the deployed URL with a question. Do not expose a personal paid token in a public app without access controls.

## Task 2: Hugging Face Spaces
Create a Space at https://huggingface.co/new-space using Docker SDK and blank template. Upload the project files including Dockerfile and README.md. In Settings, configure HF_TOKEN as a secret if appropriate; otherwise use sidebar input. Wait for the build and test the app. Docker is chosen instead of the legacy Streamlit SDK. No local Ollama server is required.

## Task 3: Comparison
Streamlit Community Cloud is convenient for GitHub-based Streamlit apps, but offers less control over the runtime. Hugging Face Spaces supports Docker and optional accelerator hardware, but Docker setup and resource limits need attention. Use Streamlit Cloud for quick dashboards and simple apps; use Spaces for model demos and custom containers. Both may have resource limits, sleeping instances and inference costs.

## Record actual results
- GitHub repository URL:
- Streamlit deployed URL:
- Hugging Face Space URL:
- Test question and actual response:
- Deployment screenshots:

Deployment and inference have not been tested by the author of this reference. Fill in actual results after testing.
