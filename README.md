# Campus Bureaucracy Navigation Intelligence (CBNI)

A specialized language model (SLM) for generating structured execution plans to help students navigate campus bureaucracy issues.

## Overview

This project provides an end-to-end solution for automating the creation of execution plans for common campus administrative issues. The system includes:

- **Synthetic Dataset**: 200+ examples of student issues with structured execution plans
- **Trained Model**: Fine-tuned language model for generating structured JSON plans
- **Inference Server**: FastAPI-based API server
- **Web Demo**: Single-page interactive frontend

## Project Structure

```
antigravity_build/
├── data/
│   ├── synthetic_dataset.jsonl      # Training dataset (200 examples)
│   └── data_metadata.json            # Dataset metadata
├── models/
│   └── final/                        # Trained model checkpoints
├── exports/                          # Exported models (ONNX, GGML, etc.)
├── eval/
│   ├── report.json                   # Automated evaluation metrics
│   └── report.md                     # Human-readable evaluation report
├── server/
│   └── app.py                        # FastAPI inference server
├── frontend/
│   └── index.html                    # Web demo interface
├── logs/                             # Training logs and metadata
├── templates/
│   └── structured_prompt.txt         # Few-shot prompt template
├── generate_dataset.py               # Dataset generation script
├── safety_checks.py                  # Safety validation script
├── train_model.py                    # Model training script
├── evaluate_model.py                 # Model evaluation script
├── sanity_report.txt                 # Safety check report
├── DATA_NOTE.txt                     # Data anonymization notes
├── LICENSE                            # MIT License
└── README.md                          # This file
```

## Requirements

### Python Version
- Python 3.8 or higher

### Core Dependencies
```
torch>=2.0.0
transformers>=4.30.0
datasets>=2.12.0
fastapi>=0.100.0
uvicorn>=0.23.0
sentence-transformers>=2.2.0
peft>=0.4.0
bitsandbytes>=0.41.0  # For GPU quantization (optional)
```

### Installation

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install torch transformers datasets fastapi uvicorn sentence-transformers peft bitsandbytes accelerate
```

## Quick Start

### 1. Generate Dataset (if not already generated)

```bash
cd antigravity_build
python generate_dataset.py
```

This creates `data/synthetic_dataset.jsonl` with 200 examples.

### 2. Run Safety Checks

```bash
python safety_checks.py
```

This generates `sanity_report.txt` with safety validation results.

### 3. Train Model

The training script automatically detects available hardware:

**CPU Mode** (default if no GPU or <8GB VRAM):
```bash
python train_model.py
```
- Uses `google/flan-t5-small`
- 5 epochs, batch size 8
- Training time: ~30-60 minutes on CPU

**GPU Mode** (if CUDA GPU with >=8GB VRAM available):
```bash
python train_model.py
```
- Uses QLoRA with 4-bit quantization
- 3 epochs, batch size 1 with gradient accumulation
- Training time: ~15-30 minutes on GPU

### 4. Evaluate Model

```bash
python evaluate_model.py
```

This generates evaluation reports in `eval/report.json` and `eval/report.md`.

### 5. Start Inference Server

```bash
cd server
python app.py --local-only --port 8000
```

The server will be available at `http://localhost:8000`

### 6. Open Web Demo

Open `frontend/index.html` in a web browser, or serve it:

```bash
# Using Python's HTTP server
cd frontend
python -m http.server 8080
```

Then open `http://localhost:8080` in your browser.

## API Usage

### Generate Execution Plan

**Endpoint**: `POST /generate`

**Request Body**:
```json
{
  "title": "Lost Student ID",
  "description": "I lost my student ID two days before final exams and need it urgently.",
  "team_size": 3,
  "timeframe_weeks": 2,
  "constraints": "No internet access available"
}
```

**Response**:
```json
{
  "output": {
    "title": "Lost Student ID - Exam Urgent",
    "elevator_pitch": "...",
    "goals": ["...", "..."],
    "milestones": [...],
    "roles": [...],
    "tech_stack": [...],
    "risks": [...],
    "success_criteria": [...],
    "est_hours": 12
  },
  "explainability": [
    {
      "example_id": 0,
      "similarity": 0.85,
      "input": "...",
      "output_summary": "..."
    }
  ],
  "metadata": {
    "seed": 42,
    "model_used": "trained_slm",
    "generation_time": "..."
  }
}
```

### Health Check

**Endpoint**: `GET /`

Returns server status and model loading information.

## Data Specification

Each example in the dataset follows this schema:

```json
{
  "instruction": "Given the student issue input, produce a structured execution plan.",
  "input": "Student issue description (1-5 sentences)",
  "output": {
    "title": "Short descriptive title",
    "elevator_pitch": "1 paragraph summary",
    "goals": ["goal1", "goal2", "goal3"],
    "milestones": [
      {
        "name": "Milestone name",
        "duration_days": 3,
        "tasks": ["task1", "task2", "task3"],
        "deliverable": "Deliverable description"
      }
    ],
    "roles": [
      {
        "role": "Role name",
        "skills": ["skill1", "skill2"],
        "time_commitment_hours": 4
      }
    ],
    "tech_stack": ["technology1", "technology2"],
    "risks": [
      {
        "risk": "Risk description",
        "probability": "low|medium|high",
        "mitigation": "Mitigation strategy"
      }
    ],
    "success_criteria": ["criterion1", "criterion2"],
    "est_hours": 15
  }
}
```

## Evaluation Metrics

The evaluation script computes:

1. **Field Presence Rate**: Percentage of outputs containing all required fields (target: >=95%)
2. **Semantic Similarity**: Cosine similarity between generated and gold outputs (target: >=0.6)
3. **Milestone Coverage**: Fuzzy matching of milestone tasks
4. **Role Match Accuracy**: Matching of role names and skills

## Model Export

### ONNX Export (CPU-friendly)

```python
from transformers import T5ForConditionalGeneration
import torch

model = T5ForConditionalGeneration.from_pretrained("models/final")
# Export to ONNX (requires onnxruntime)
# See transformers documentation for ONNX export
```

### GGML Export (for llama.cpp)

For quantized models, use conversion scripts from the model's repository.

## Safety & Privacy

- **No Real PII**: All data is synthetic. No real student records are used.
- **Anonymization**: Names, IDs, and contact information use placeholders.
- **Synthetic Contacts**: All contact information is clearly marked as synthetic.
- **Data Provenance**: See `DATA_NOTE.txt` for details on data generation and anonymization.

## Known Limitations

1. **Model Size**: The default CPU model (flan-t5-small) is compact but may have limited reasoning capacity.
2. **JSON Parsing**: Generated outputs may require post-processing to ensure valid JSON.
3. **Context Length**: Limited to 512 tokens per input/output.
4. **Training Time**: Full training may take 30-60 minutes on CPU.

## Fallback Mode

If training fails or is too slow, a prompt-compressed demo is available:

```bash
python demo_infer.py --prompt_template templates/structured_prompt.txt
```

This uses few-shot prompting with the base model instead of fine-tuning.

## Troubleshooting

### Model Not Loading
- Check that `models/final/` contains model files
- Verify transformers library version compatibility
- Try re-running training

### Out of Memory (OOM)
- Reduce batch size in training script
- Use gradient accumulation
- Switch to CPU mode if GPU memory is insufficient

### API Server Not Starting
- Check port 8000 is not in use
- Verify model path is correct
- Check FastAPI and uvicorn are installed

## License

MIT License - see `LICENSE` file for details.

## Acknowledgements

This project uses the following open-source packages:
- Transformers (Hugging Face)
- PyTorch
- FastAPI
- Sentence Transformers
- PEFT / LoRA
- BitsAndBytes (for quantization)

See `ACKNOWLEDGEMENTS.md` for full list.

## Citation

If you use this dataset or model, please cite:

```
Campus Bureaucracy Navigation Intelligence (CBNI)
Synthetic Dataset and Specialized Language Model
2024
```

See `CITATION.md` for details.

## Contact & Support

For issues or questions, please refer to the project documentation or create an issue in the repository.

---

**Note**: This is a demonstration project. For production use, additional safety checks, validation, and monitoring should be implemented.

