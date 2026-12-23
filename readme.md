# Guardrails & Safety classroom demos

Four Python scripts cover the [Guardrails & Safety deck](../Guardrails%20%26%20Safety%20%281%29.pptx). Use fake library data to practice regex checks, meaning-based comparisons, policy prompts, output checks, and a defensive evaluation drill.

## Setup on Windows PowerShell

Open PowerShell in this `code` folder. Use Python 3.12 and create the folder's virtual environment if you are setting up a fresh copy.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

The first semantic run downloads the public MiniLM model. Run that command before class to populate the model cache and see how long startup takes on your computer. Python runs the model on the local CPU. The public model download uses an internet connection and requires zero API keys. [MiniLM model page](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)

For student copies, distribute the source files, guides, and `.env.example`. Each student creates their own `.venv` and uses a private `.env` only for optional live demos.

- [Trainer guide](trainer%20guide.md) gives a run order with practice inputs.
- [Student guide](student_guide.md) explains the design, scripts, and functions.
- [API key setup](api_key_setup.md) covers the optional live OpenAI policy demo.
