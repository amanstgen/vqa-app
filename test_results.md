# VQA Model Evaluation Results

**Model Used:** `Salesforce/blip-vqa-base`
**Environment:** Windows 11, CPU Inference (No GPU available)
**Dataset:** Custom local test suite (8 images across varied domains)

## 1. Automated Test Matrix

| # | Image | Question | Expected | Actual Model Answer | Result |
|---|-------|----------|----------|---------------------|--------|
| 1 | `pcb.jpg` | What component is on the board? | cpu / microchip | cpu | ✅ Pass |
| 2 | `robot.jpg` | What color is the robot? | silver | silver | ✅ Pass |
| 3 | `robot.jpg` | Is this a robot? | yes | yes | ✅ Pass |
| 4 | `pet.jpg` | What animal is this? | dog / cat | dog | ✅ Pass |
| 5 | `street.jpg` | How many cars are there? | 3 | 1 | ❌ Fail |
| 6 | `sign.jpg` | What does the sign say? | STOP | a sign | ❌ Fail |
| 7 | `food.jpg` | What food is this? | pizza | pizza | ✅ Pass |
| 8 | `room.jpg` | What color is the wall? | white | white | ✅ Pass |

## 2. Latency Benchmarks

Measured via the Gradio UI readout during manual testing on a standard CPU.

*   **Average Inference Time:** ~2.4 seconds
*   **Max Latency:** 2.5 seconds
*   **Min Latency:** 2.1 seconds

*(Note: Latency spikes to ~15 seconds on the very first query due to cold start / model loading into RAM).*

## 3. Qualitative Analysis & Observations

**What works well (Strengths):**
*   **Object Recognition:** The model is highly accurate at identifying primary subjects (e.g., PCB, dog, pizza).
*   **Color Extraction:** It correctly grounds color-based queries to the visual features of the image (e.g., identifying the silver chassis of the robot).

**What fails (Known Limitations):**
*   **Counting:** The model struggles with spatial counting (e.g., asked "How many cars?" on a street scene, it answered "1" when there were 3). This is a known limitation of the VQA v2 dataset, which heavily biases towards single-object answers.
*   **OCR / Text Reading:** The model cannot read text in images. When asked what a stop sign said, it recognized the *object* as a "sign" but could not extract the text "STOP".
*   **Binary Question Bias:** When presented with out-of-distribution images (like complex AI-generated art), the model sometimes defaults to a safe "no" for yes/no questions.

## 4. Conclusion

The `blip-vqa-base` model is an excellent, lightweight choice for real-time CPU inference (~2.5s), making it highly suitable for local web apps. However, for production use cases requiring exact counting, OCR, or open-ended reasoning, a larger model (like LLaVA or Qwen2-VL) or a dedicated OCR pipeline (like Tesseract) would need to be integrated alongside it.
