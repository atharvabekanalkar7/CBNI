# Acknowledgements

This project uses the following open-source packages and resources:

## Core Libraries

- **PyTorch** - Deep learning framework
  - License: BSD-style
  - https://pytorch.org/

- **Transformers** (Hugging Face) - Pre-trained models and training utilities
  - License: Apache 2.0
  - https://huggingface.co/transformers

- **Datasets** (Hugging Face) - Dataset loading and processing
  - License: Apache 2.0
  - https://huggingface.co/docs/datasets

- **FastAPI** - Web framework for API
  - License: MIT
  - https://fastapi.tiangolo.com/

- **Uvicorn** - ASGI server
  - License: BSD
  - https://www.uvicorn.org/

- **Sentence Transformers** - Semantic similarity computation
  - License: Apache 2.0
  - https://www.sbert.net/

## Model Training

- **PEFT** (Parameter-Efficient Fine-Tuning) - LoRA implementation
  - License: Apache 2.0
  - https://github.com/huggingface/peft

- **BitsAndBytes** - Quantization utilities
  - License: MIT
  - https://github.com/TimDettmers/bitsandbytes

- **Accelerate** - Training acceleration
  - License: Apache 2.0
  - https://github.com/huggingface/accelerate

## Pre-trained Models

- **google/flan-t5-small** - Base model for CPU training
  - License: Apache 2.0
  - https://huggingface.co/google/flan-t5-small

- **TinyLlama/TinyLlama-1.1B-Chat-v1.0** - Base model for GPU training (if used)
  - License: Apache 2.0
  - https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0

- **all-MiniLM-L6-v2** - Sentence transformer for embeddings
  - License: Apache 2.0
  - https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2

## Development Tools

- **Python** - Programming language
  - License: PSF License
  - https://www.python.org/

## Data

- All training data is synthetically generated
- No external datasets were used
- See DATA_NOTE.txt for data generation details

## Special Thanks

- Hugging Face for providing excellent open-source ML tools
- The open-source community for maintaining these valuable libraries

---

**Note**: This list may not be exhaustive. Please refer to individual package licenses for complete terms and conditions.

