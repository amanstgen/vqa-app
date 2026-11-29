"""Model loading + inference for the VQA app (BLIP-VQA-base)."""
import time

import torch
from PIL import Image
from transformers import BlipForQuestionAnswering, BlipProcessor

MODEL_ID = "Salesforce/blip-vqa-base"
device = "cuda" if torch.cuda.is_available() else "cpu"

# Load once at import time, not inside the UI callback.
processor = BlipProcessor.from_pretrained(MODEL_ID)
model = BlipForQuestionAnswering.from_pretrained(MODEL_ID).to(device).eval()


def answer(image: Image.Image, question: str, max_new_tokens: int = 20) -> str:
    image = image.convert("RGB")
    inputs = processor(image, question, return_tensors="pt").to(device)
    with torch.inference_mode():
        out = model.generate(**inputs, max_new_tokens=max_new_tokens)
    return processor.decode(out[0], skip_special_tokens=True)


def timed_answer(image: Image.Image, question: str):
    t0 = time.perf_counter()
    text = answer(image, question)
    return text, time.perf_counter() - t0


# Warm-up so the first real query isn't slow.
answer(Image.new("RGB", (224, 224)), "test")

if __name__ == "__main__":
    import sys

    path = sys.argv[1] if len(sys.argv) > 1 else "samples/pet.jpg"
    q = sys.argv[2] if len(sys.argv) > 2 else "What animal is this?"
    print(f"device={device}")
    print(answer(Image.open(path), q))
