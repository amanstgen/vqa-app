"""Gradio UI for the VQA app. Run: python app.py"""
import os

import gradio as gr

from vqa_core import MODEL_ID, device, timed_answer

EXAMPLES = [
    ["samples/pcb.jpg", "What component is on the board?"],
    ["samples/street.jpg", "How many cars are there?"],
    ["samples/pet.jpg", "What animal is this?"],
    ["samples/food.jpg", "What food is this?"],
    ["samples/room.jpg", "What color is the wall?"],
]
EXAMPLES = [e for e in EXAMPLES if os.path.exists(e[0])]  # only show images that exist


def vqa_ui(image, question):
    if image is None:
        return "⚠️ Please upload an image first."
    if not question or not question.strip():
        return "⚠️ Please type a question."
    try:
        text, secs = timed_answer(image, question.strip())
        return f"{text}\n\n(answered in {secs:.1f}s on {device})"
    except Exception as e:  # noqa: BLE001
        return f"❌ Error: {e}"


with gr.Blocks(title="Visual Question Answering") as demo:
    gr.Markdown(
        "# 🖼️ Visual Question Answering\n"
        "Upload an image and ask a natural-language question.  \n"
        f"Powered by **{MODEL_ID}** (ViT image encoder + text encoder/decoder)."
    )
    with gr.Row():
        with gr.Column():
            img_in = gr.Image(type="pil", label="Image")
            q_in = gr.Textbox(label="Question", placeholder="e.g. What color is the car?")
            btn = gr.Button("Ask", variant="primary")
        with gr.Column():
            ans_out = gr.Textbox(label="Answer", interactive=False, lines=3)
            if EXAMPLES:
                gr.Examples(examples=EXAMPLES, inputs=[img_in, q_in], label="Try these")

    btn.click(vqa_ui, [img_in, q_in], ans_out)
    q_in.submit(vqa_ui, [img_in, q_in], ans_out)

if __name__ == "__main__":
    demo.launch()
