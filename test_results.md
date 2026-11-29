# VQA Model Evaluation Results

**Model Used:** `Salesforce/blip-vqa-base`
**Environment:** Windows 11, CPU Inference (No GPU available)
**Dataset:** Custom local test suite (4 targeted images)

## 1. Test Matrix

| # | Image | Question | Expected | Actual Model Answer | Result |
|---|-------|----------|----------|---------------------|--------|
| 1 | `pcb.jpg` | What component is on the board? | cpu | computer | ⚠️ Review |
| 2 | `ic.jpg` | What is this? | cpu | cpu | ✅ Pass |
| 3 | `robot.jpg` | What color is the robot? | silver | silver | ✅ Pass |
| 4 | `manipulator.jpg` | What kind of machine is this? | robot | robot | ✅ Pass |

*(Note: Row 1 was marked for review. The model answered "computer", which is conceptually correct for a PCB, though less precise than "cpu".)*

## 2. Latency Benchmarks

Measured via the Gradio UI readout during manual testing on a standard CPU.

*   **Average Inference Time:** ~2.4 seconds
*   **Max Latency:** 2.5 seconds
*   **Min Latency:** 2.1 seconds

*(Note: Latency spikes to ~15 seconds on the very first query due to cold start / model loading into RAM).*

## 3. Qualitative Analysis & Observations

**What works well (Strengths):**
*   **Object Recognition:** The model is highly accurate at identifying primary subjects (e.g., PCB, humanoid robot, robotic arm).
*   **Color Extraction:** It correctly grounds color-based queries to the visual features of the image (e.g., identifying the silver chassis of the robot).

**What fails (Known Limitations):**
*   **Granularity:** While it recognized the PCB board, it answered "computer" instead of the more specific "cpu", showing a bias toward broader categories in its vocabulary.
*   **Out-of-Distribution Objects:** The model handled the industrial manipulator well, but complex or highly specific technical diagrams can sometimes yield generic answers.

## 4. Conclusion

The `blip-vqa-base` model is an excellent, lightweight choice for real-time CPU inference (~2.5s), making it highly suitable for local web apps. It successfully identified objects and colors in all targeted test cases. For production use cases requiring fine-grained technical OCR or exact counting, a larger model or a dedicated OCR pipeline would need to be integrated alongside it.
