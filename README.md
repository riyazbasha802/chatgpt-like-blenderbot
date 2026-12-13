# Create Your Own ChatGPT-Like Website

A beginner-friendly conversational AI website built with **Python, Gradio, Hugging Face Transformers, and Facebook BlenderBot**.

## Features

- Chat-style web interface
- Facebook `blenderbot-400M-distill` model
- Recent conversation context
- GPU support when CUDA is available; CPU fallback
- Adjustable generation settings through environment variables
- Example prompts and basic responsible-use notice

> This is a learning/demo project, not a replica of ChatGPT. BlenderBot is an older research model and may produce inaccurate or repetitive responses.

## 1. Requirements

- Python 3.10 or 3.11 recommended
- Internet connection for the first model download
- Around 2–3 GB of free disk space is recommended for model files and dependencies
- 8 GB RAM is a practical starting point for CPU use; performance depends on your computer
- Optional NVIDIA GPU with a compatible PyTorch/CUDA installation

## 2. Setup

Open a terminal in this project folder.

### Windows

```bash
py -3.10 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### macOS / Linux

```bash
python3.10 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If the `torch` installation fails, use the official PyTorch installation selector:
https://pytorch.org/get-started/locally/

## 3. Run the website

```bash
python app.py
```

Open the local URL shown in the terminal (normally `http://127.0.0.1:7860`).

The first run downloads the BlenderBot model from Hugging Face. This can take time. Later launches use the cached model.

## 4. Project structure

```text
chatgpt_like_blenderbot/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
└── assets/
    └── README.md
```

## 5. Customize the model

The default model is `facebook/blenderbot-400M-distill`. You can set another compatible BlenderBot model using the `MODEL_NAME` environment variable.

Windows PowerShell:

```powershell
$env:MODEL_NAME="facebook/blenderbot-400M-distill"
$env:MAX_NEW_TOKENS="120"
python app.py
```

macOS / Linux:

```bash
MODEL_NAME=facebook/blenderbot-400M-distill MAX_NEW_TOKENS=120 python app.py
```

## 6. How it works

1. Gradio displays the chat interface in the browser.
2. A user message and recent conversation turns are assembled into a prompt.
3. The Hugging Face tokenizer converts the prompt into model tokens.
4. BlenderBot generates a response.
5. The generated tokens are decoded and displayed in the chat.

## 7. Troubleshooting

- **Slow first start:** the model must be downloaded before it can run.
- **Out of memory:** close other applications, reduce `MAX_NEW_TOKENS`, or use a machine with more RAM/GPU memory.
- **Import/version errors:** activate the virtual environment and reinstall with `pip install -r requirements.txt`.
- **Torch/CUDA errors:** install the PyTorch build that matches your operating system and CUDA setup.
- **Port already in use:** set `PORT` to another value, such as `7861`.

## 8. Deployment

For a beginner-friendly hosted demo, create a Hugging Face Space and choose the **Gradio** SDK. Upload `app.py` and `requirements.txt`. The model is downloaded when the Space starts. Check the Space hardware limits before selecting the 400M model.

For a public deployment, review the model license, hosting costs, privacy implications, and Hugging Face usage terms. Do not expose secrets in source code.

## 9. Learning outcomes

- Large language model basics
- Tokenization and text generation
- Prompt/context construction
- Gradio UI development
- Hugging Face model integration
- Local testing and deployment basics

## References

- BlenderBot model: https://huggingface.co/facebook/blenderbot-400M-distill
- Transformers documentation: https://huggingface.co/docs/transformers
- Gradio documentation: https://www.gradio.app/docs
- Hugging Face Spaces: https://huggingface.co/docs/hub/spaces

## License

This project code is provided for educational use. The BlenderBot model and its weights are subject to the model's own license and terms; see the model page.
