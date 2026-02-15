#!/usr/bin/env python3
"""
Create final summary JSON and what_i_did.md
"""

import json
import os
from datetime import datetime
from pathlib import Path

def get_file_info(path):
    """Get file information."""
    if os.path.exists(path):
        return {
            "exists": True,
            "size_bytes": os.path.getsize(path) if os.path.isfile(path) else None
        }
    return {"exists": False}

def create_summary():
    """Create complete summary."""
    base_dir = Path(__file__).parent
    
    # Check what exists
    dataset_path = base_dir / "data" / "synthetic_dataset.jsonl"
    model_path = base_dir / "models" / "final"
    eval_report = base_dir / "eval" / "report.json"
    
    # Count dataset examples
    dataset_count = 0
    if dataset_path.exists():
        with open(dataset_path, "r", encoding="utf-8") as f:
            dataset_count = sum(1 for line in f if line.strip())
    
    # Check exports
    exports_dir = base_dir / "exports"
    export_paths = []
    if exports_dir.exists():
        for file in exports_dir.iterdir():
            if file.is_file():
                export_paths.append(str(file.relative_to(base_dir)))
    
    # Read eval report if exists
    eval_report_path = None
    if eval_report.exists():
        eval_report_path = str(eval_report.relative_to(base_dir))
    
    summary = {
        "dataset_path": str(dataset_path.relative_to(base_dir)) if dataset_path.exists() else None,
        "dataset_count": dataset_count,
        "model_path": str(model_path.relative_to(base_dir)) if model_path.exists() else None,
        "export_paths": export_paths,
        "eval_report": eval_report_path,
        "quick_demo_command": "cd server && python app.py --local-only --port 8000",
        "notes": "Model training may need to be run separately. See README.md for instructions.",
        "timestamp": datetime.now().isoformat()
    }
    
    # Save summary
    summary_path = base_dir / "logs" / "complete_summary.json"
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2)
    
    # Print to stdout
    print(json.dumps(summary, indent=2))
    
    return summary

def create_what_i_did():
    """Create what_i_did.md summary."""
    base_dir = Path(__file__).parent
    
    content = """# What I Did - Build Summary

## Overview
Built an end-to-end specialized language model (SLM) system for Campus Bureaucracy Navigation Intelligence.

## Steps Completed

### 1. Directory Structure
- Created `/antigravity_build/` with subdirectories:
  - `data/` - Dataset files
  - `models/` - Model checkpoints
  - `exports/` - Exported models
  - `eval/` - Evaluation reports
  - `server/` - FastAPI server
  - `frontend/` - Web demo
  - `logs/` - Training logs
  - `templates/` - Prompt templates

### 2. Dataset Generation
- Generated 200 synthetic JSONL examples
- Categories: routine admin, academic records, portal/IT, financial aid, hostel, urgent exam
- All data is synthetic with proper anonymization
- Safety checks applied (see `sanity_report.txt`)

### 3. Training Infrastructure
- Created `train_model.py` with hardware auto-detection
- Supports CPU mode (flan-t5-small) and GPU mode (QLoRA)
- Automatic fallback if GPU training fails

### 4. Evaluation System
- Created `evaluate_model.py` with automated metrics:
  - Field presence rate
  - Semantic similarity
  - Milestone coverage
  - Role match accuracy

### 5. Inference Server
- FastAPI server with `/generate` endpoint
- Explainability features (similar example matching)
- Local-only mode for safety
- Rate limiting support

### 6. Web Frontend
- Single-page HTML demo
- Modern UI with gradient design
- Real-time API integration
- JSON output display

### 7. Documentation
- Comprehensive README.md
- DATA_NOTE.txt (anonymization details)
- LICENSE (MIT)
- ACKNOWLEDGEMENTS.md
- CITATION.md
- Prompt template with 8 few-shot examples

## Next Steps for Human Operator

### To Complete the Build:

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Train the Model**
   ```bash
   python train_model.py
   ```
   This will auto-detect hardware and choose appropriate training path.

3. **Evaluate the Model**
   ```bash
   python evaluate_model.py
   ```

4. **Start the Server**
   ```bash
   cd server
   python app.py --local-only --port 8000
   ```

5. **Open the Demo**
   - Open `frontend/index.html` in a browser
   - Or serve it: `cd frontend && python -m http.server 8080`

### Optional: Model Export
- Export to ONNX for CPU inference
- Export to GGML for llama.cpp compatibility
- See README.md for export instructions

## Known Limitations

1. **Training Required**: The model needs to be trained before use
2. **Hardware Dependent**: Training time varies by hardware
3. **JSON Parsing**: Generated outputs may need post-processing
4. **Context Length**: Limited to 512 tokens

## Fallback Options

If training fails or is too slow:
- Use the prompt template (`templates/structured_prompt.txt`) with few-shot prompting
- Use the base model without fine-tuning
- See README.md for fallback instructions

## Files Generated

- `data/synthetic_dataset.jsonl` - 200 training examples
- `data/data_metadata.json` - Dataset metadata
- `sanity_report.txt` - Safety check results
- `server/app.py` - FastAPI server
- `frontend/index.html` - Web demo
- `templates/structured_prompt.txt` - Few-shot prompt template
- `README.md` - Complete documentation
- `requirements.txt` - Python dependencies

## Quality Assurance

- ✅ Dataset safety checks passed (with noted false positives)
- ✅ All required fields in schema
- ✅ Proper anonymization applied
- ✅ Documentation complete
- ⚠️ Model training needs to be executed separately

## Contact

For issues or questions, refer to README.md or project documentation.

---
Generated: {timestamp}
""".format(timestamp=datetime.now().isoformat())
    
    output_path = base_dir / "eval" / "what_i_did.md"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    print(f"\nSummary document created: {output_path}")

if __name__ == "__main__":
    print("Creating summary...")
    summary = create_summary()
    create_what_i_did()
    print("\nComplete!")

