# Multimodal Visual Question Answering (VQA) App

A small web app that answers natural-language questions about an uploaded image,
using the pre-trained **Salesforce/blip-vqa-base** vision-language model behind a Gradio UI.

## Demo

**User Interface:**
![UI](screenshots/ui.png)

**Example 1:**
![Example 1](screenshots/qa_1.png)

**Example 2:**
![Example 2](screenshots/qa_2.png)

## How to run
```bash
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py                                      # opens http://127.0.0.1:7860
```
Quick pipeline check without the UI: `python vqa_core.py samples/pet.jpg "What animal is this?"`
Run the test set: `python run_tests.py` (writes `test_results.md`).

## Architecture (BLIP-VQA)
1. **Processor:** resizes and normalizes the image (384×384) and tokenizes the question (BERT tokenizer).
2. **Image encoder:** a Vision Transformer (ViT) splits the image into patches and produces patch embeddings.
3. **Question encoder:** a BERT-style text encoder whose layers use **cross-attention** over the image
   patch embeddings, so the question representation is grounded in the image.
4. **Answer decoder:** a text decoder (also cross-attending to the image-grounded question
   representation) generates the answer token by token, so answers are open-vocabulary
   rather than picked from a fixed list.
5. **Pre-training:** BLIP was pre-trained on large image-text data with a bootstrapping scheme
   (a captioner and a filter clean noisy web captions), then fine-tuned on VQA v2.

## Design choices
- BLIP-base over LLaVA/Qwen-VL-class models: roughly 1 GB vs several GB, runs on CPU in seconds.
- Model is loaded once at import time and warmed up, so each query only pays inference cost.
- Logic lives in `vqa_core.py`, UI in `app.py`, so the model can be tested without Gradio.

## Known limitations
- Short answers only (trained on VQA v2); no long explanations.
- Weak at counting, reading text (no dedicated OCR), and fine-grained spatial reasoning.
- English only; inherits dataset biases.
- See `test_results.md` for observed successes and failures.

## Next steps
- Swap in a stronger VLM (e.g. Qwen2-VL-2B) for open-ended reasoning.
- Show top-k answers with confidence; add follow-up questions on the same image.
