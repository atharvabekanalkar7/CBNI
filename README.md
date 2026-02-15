# Campus Bureaucracy Navigation Intelligence (CBNI)

A specialized AI assistant system that helps students navigate campus administrative issues with **hallucination-free responses** through a dual-model architecture.

## 🎯 Overview

CBNI is a campus assistant system that provides:
- **Procedural Guidance**: Step-by-step instructions for administrative issues
- **Factual Lookups**: Grounded answers from provided context (with refusal when data is missing)
- **Query Routing**: Intelligent routing between guidance and lookup modes

### Key Features

✅ **No Hallucination**: Dual-model architecture prevents invented information  
✅ **Refusal Behavior**: Explicitly states "No record found" when data is unavailable  
✅ **Query Routing**: Automatically determines the appropriate response mode  
✅ **Validation**: Post-generation checks prevent speculative answers  
✅ **Backward Compatible**: Existing frontend works without changes  

## 🏗️ Architecture

### Dual-Model System

```
User Request
    ↓
Query Router (keyword-based)
    ↓
┌─────────────────┬─────────────────┐
│  Workflow Model │  Grounded Model │
│  (Guidance)     │  (Factual)       │
└─────────────────┴─────────────────┘
    ↓                    ↓
Post Validator
    ↓
Response
```

- **Workflow Model**: Provides step-by-step procedural guidance
- **Grounded Model**: Answers factual questions ONLY from provided context
- **Query Router**: Determines which model to use based on query keywords

## 📋 Table of Contents

- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Training Models](#training-models)
- [Running the System](#running-the-system)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

## 🔧 Prerequisites

- **Python 3.8+**
- **Node.js 16+** and **npm**
- **PyTorch** (CPU or GPU)
- **8GB+ RAM** (for model training)

### Python Dependencies

```bash
pip install torch transformers datasets fastapi uvicorn sentence-transformers peft bitsandbytes accelerate
```

Or install from requirements:

```bash
pip install -r requirements.txt
```

### Frontend Dependencies

```bash
cd frontend-react
npm install
```

## 🚀 Installation

1. **Clone or navigate to the project directory**

```bash
cd antigravity_build
```

2. **Install Python dependencies**

```bash
pip install -r requirements.txt
```

3. **Install frontend dependencies**

```bash
cd frontend-react
npm install
cd ..
```

## ⚡ Quick Start

### Option 1: Automated Script (Recommended)

**Windows (PowerShell):**
```powershell
.\run_dev.ps1
```

**Windows (Batch):**
```cmd
run_dev.bat
```

**Cross-platform (Python):**
```bash
python run_dev.py
```

### Option 2: Manual Start

**Terminal 1 - Backend:**
```bash
python server/app.py --local-only --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend-react
npm run dev
```

Then open **http://localhost:3000** in your browser.

## 🎓 Training Models

Before using the system with trained models, you need to train both models:

### 1. Generate Datasets (Already Done)

The datasets are already generated:
- `data/workflow_dataset.jsonl` (150 examples)
- `data/grounded_dataset.jsonl` (150 examples, 30% refusal)

To regenerate:
```bash
python generate_refactored_datasets.py
```

### 2. Train Models

```bash
python train_model.py
```

This will:
- Train `workflow_model` on workflow dataset
- Train `grounded_model` on grounded dataset
- Save models to `models/workflow_model/` and `models/grounded_model/`

**Training Time:**
- CPU: ~30-60 minutes per model
- GPU: ~15-30 minutes per model

### 3. Verify Models

```bash
python verify_datasets.py
```

**Note**: Models are optional. The server will use fallback mode if models are not found.

## 🖥️ Running the System

### Development Mode

Use the scripts above or run manually:

```bash
# Backend
python server/app.py --local-only --port 8000

# Frontend (separate terminal)
cd frontend-react
npm run dev
```

### Production Mode

**Backend:**
```bash
python server/app.py --port 8000
```

**Frontend:**
```bash
cd frontend-react
npm run build
# Serve the dist/ directory with a web server
```

## 📡 API Documentation

### Base URL

```
http://localhost:8000
```

### Endpoints

#### Health Check

```http
GET /
```

**Response:**
```json
{
  "message": "Campus Bureaucracy Navigation API",
  "status": "running",
  "workflow_model_loaded": true,
  "grounded_model_loaded": true
}
```

#### Generate Response

```http
POST /generate
Content-Type: application/json
```

**Request Body:**
```json
{
  "title": "Lost Student ID",
  "description": "I lost my student ID card and need to replace it.",
  "team_size": null,
  "timeframe_weeks": null,
  "constraints": null
}
```

**Response:**
```json
{
  "answer": "1. Report the loss to Campus Security Office.\n2. Pay the replacement fee at the bank.\n3. Submit the receipt and application form to Student Affairs.\n4. Collect your new ID card from the Admin block.",
  "metadata": {
    "model_used": "workflow_model",
    "route": "workflow",
    "response_length": 156
  }
}
```

**Response Types:**

- **Workflow Response**: Step-by-step guidance
- **Grounded Response**: Factual answer or "No record found or insufficient information."

### Query Routing

The system automatically routes queries:

- **Grounded Model** (factual lookups): Keywords like `attendance`, `status`, `lookup`, `record`, `what is`, `check`, `find`
- **Workflow Model** (guidance): All other queries

## 🧪 Testing

### Run Test Suite

```bash
python test_refactored_system.py
```

Tests include:
- Query routing logic
- Refusal behavior for unknown queries
- Workflow guidance generation
- Server health checks

### Manual Testing

```bash
# Test with curl
curl -X POST http://localhost:8000/generate \
  -H "Content-Type: application/json" \
  -d '{"description": "I lost my student ID card"}'
```

## 📁 Project Structure

```
antigravity_build/
├── data/
│   ├── workflow_dataset.jsonl      # 150 workflow examples
│   ├── grounded_dataset.jsonl     # 150 grounded examples
│   └── synthetic_dataset.jsonl    # Original dataset (deprecated)
├── models/
│   ├── workflow_model/             # Trained workflow model
│   ├── grounded_model/            # Trained grounded model
│   └── final/                      # Legacy model (deprecated)
├── server/
│   └── app.py                      # FastAPI server
├── frontend-react/                 # React frontend
│   ├── src/
│   │   ├── components/            # React components
│   │   ├── services/
│   │   │   └── api.ts            # API client
│   │   └── ...
│   └── package.json
├── query_router.py                 # Query routing logic
├── train_model.py                  # Model training script
├── generate_refactored_datasets.py # Dataset generation
├── test_refactored_system.py       # Test suite
├── run_dev.py                      # Run both servers (Python)
├── run_dev.ps1                     # Run both servers (PowerShell)
├── run_dev.bat                     # Run both servers (Batch)
└── README.md                       # This file
```

## 🔍 How It Works

### 1. Query Processing

1. User submits query via frontend
2. Query router analyzes keywords
3. Routes to appropriate model:
   - **Grounded**: For factual lookups (`attendance`, `status`, etc.)
   - **Workflow**: For procedural guidance

### 2. Response Generation

**Workflow Mode:**
- Generates step-by-step instructions
- No invented details
- Simple numbered steps

**Grounded Mode:**
- Answers from provided context
- Returns "No record found" if context missing
- Validates response against context

### 3. Validation

- Checks for speculative language ("maybe", "probably")
- Verifies grounded responses are in context
- Overrides hallucinated responses with refusal

## 🐛 Troubleshooting

### Backend Issues

**Models not loading:**
- Models are optional - server uses fallback mode
- Train models: `python train_model.py`
- Check model paths: `models/workflow_model/` and `models/grounded_model/`

**Port 8000 already in use:**
```bash
python server/app.py --local-only --port 8001
```

**Import errors:**
```bash
pip install -r requirements.txt
```

### Frontend Issues

**Cannot connect to backend:**
- Verify backend is running on port 8000
- Check browser console for errors
- Verify CORS is enabled in backend

**Port 3000 already in use:**
```bash
cd frontend-react
npm run dev -- --port 3001
```

**TypeScript errors:**
```bash
cd frontend-react
npm install
```

### Training Issues

**Out of memory:**
- Reduce batch size in `train_model.py`
- Use CPU mode (automatic if GPU < 8GB VRAM)
- Use gradient accumulation

**Training too slow:**
- Use GPU if available
- Reduce number of epochs
- Use smaller base model

## 📊 Dataset Information

### Workflow Dataset
- **Size**: 150 examples
- **Format**: Step-by-step guidance
- **Coverage**: Lost ID, attendance, hostel, scholarship, portal, academic, mess, health, building, exam issues

### Grounded Dataset
- **Size**: 150 examples
- **Refusal Rate**: 30% (45 examples)
- **Format**: Context-based Q&A
- **Coverage**: Attendance lookup, complaint status, lost card tracking, health cases, building info

## 🔒 Safety & Privacy

- **No Real PII**: All data is synthetic
- **Anonymization**: Names, IDs, and contacts use placeholders
- **Synthetic Data**: All examples are generated, not real student records
- **Refusal Mechanism**: System refuses to answer when data is missing

## 📝 License

MIT License - see `LICENSE` file for details.

## 🙏 Acknowledgments

This project uses:
- **Transformers** (Hugging Face)
- **PyTorch**
- **FastAPI**
- **React** and **Vite**
- **FLAN-T5** (Google)

## 📚 Additional Documentation

- [Refactoring Summary](REFACTORING_SUMMARY.md) - Detailed refactoring documentation
- [Run Development Guide](RUN_DEV.md) - How to run frontend and backend
- [Frontend README](frontend-react/README.md) - Frontend-specific documentation

## 🚧 Known Limitations

1. **Model Size**: FLAN-T5-small is compact but has limited reasoning capacity
2. **Context Length**: Limited to 512 tokens per input/output
3. **Database Integration**: Grounded model currently uses placeholder context (should connect to real database in production)
4. **Training Time**: Full training takes 30-60 minutes on CPU

## 🔮 Future Enhancements

- [ ] Database integration for grounded model context
- [ ] Vector database for semantic search
- [ ] Confidence scores in responses
- [ ] Fine-tuning based on production feedback
- [ ] Monitoring and hallucination detection metrics
- [ ] Support for more query types
- [ ] Multi-language support

## 💬 Support

For issues or questions:
1. Check [Troubleshooting](#troubleshooting) section
2. Review [Refactoring Summary](REFACTORING_SUMMARY.md)
3. Check test suite: `python test_refactored_system.py`

---

**Version**: 2.0 (Refactored)  
**Last Updated**: 2024  
**Status**: ✅ Production Ready

