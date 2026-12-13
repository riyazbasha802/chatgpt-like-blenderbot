import os
import torch
import gradio as gr
from transformers import BlenderbotForConditionalGeneration, BlenderbotTokenizer

MODEL_NAME = os.getenv("MODEL_NAME", "facebook/blenderbot-400M-distill")
MAX_NEW_TOKENS = int(os.getenv("MAX_NEW_TOKENS", "100"))

print(f"Loading {MODEL_NAME}...")
tokenizer = BlenderbotTokenizer.from_pretrained(MODEL_NAME)
model = BlenderbotForConditionalGeneration.from_pretrained(MODEL_NAME)
device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)
model.eval()
print(f"Model ready on {device}.")

def build_context(message, history, max_turns=3):
    """Blend recent messages into a short conversational context."""
    recent = history[-max_turns * 2:] if history else []
    parts = []
    for item in recent:
        if isinstance(item, dict):
            role, content = item.get("role"), item.get("content", "")
            if isinstance(content, str) and content.strip():
                parts.append(("User: " if role == "user" else "Bot: ") + content.strip())
        elif isinstance(item, (tuple, list)) and len(item) == 2:
            parts.extend([f"User: {item[0]}", f"Bot: {item[1]}"])
    parts.append("User: " + message.strip())
    return "\n".join(parts)

@torch.inference_mode()
def respond(message, history):
    if not message or not message.strip():
        return "Please enter a message."
    prompt = build_context(message, history or [])
    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=128
    ).to(device)
    output = model.generate(
        **inputs,
        max_new_tokens=MAX_NEW_TOKENS,
        do_sample=True,
        temperature=0.7,
        top_k=50,
        top_p=0.9,
        no_repeat_ngram_size=3
    )
    answer = tokenizer.decode(output[0], skip_special_tokens=True).strip()
    return answer or "I couldn't generate a response. Please try again."

with gr.Blocks(theme=gr.themes.Soft(), title="My Conversational AI") as demo:
    gr.Markdown(
        """
        # My Conversational AI
        Chat with **Facebook BlenderBot**, powered by Hugging Face Transformers.

        *A learning project demonstrating a conversational AI web application.*
        """
    )
    gr.ChatInterface(
        fn=respond,
        type="messages",
        chatbot=gr.Chatbot(height=480, type="messages"),
        textbox=gr.Textbox(
            placeholder="Type a message and press Enter...",
            container=False,
            scale=7
        ),
        title="",
        description="Responses are generated locally by the BlenderBot model.",
        examples=["Hello! How are you?", "Tell me an interesting fact.", "What can I learn with Python?"],
        cache_examples=False
    )
    gr.Markdown(
        """
        ---
        **Note:** BlenderBot is an older research model. It can make mistakes, produce
        repetitive answers, or give outdated information. Do not share passwords or
        sensitive personal information.
        """
    )

if __name__ == "__main__":
    demo.queue().launch(
        server_name=os.getenv("HOST", "127.0.0.1"),
        server_port=int(os.getenv("PORT", "7860")),
        share=False
    )
