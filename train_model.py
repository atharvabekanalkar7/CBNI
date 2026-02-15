import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import json
import logging
import torch
from datetime import datetime

from transformers import (
    T5ForConditionalGeneration,
    T5Tokenizer,
    Trainer,
    TrainingArguments,
    DataCollatorForSeq2Seq
)
from datasets import Dataset

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

WORKFLOW_DATA_PATH = "data/workflow_dataset.jsonl"
GROUNDED_DATA_PATH = "data/grounded_dataset.jsonl"
OUTPUT_DIR = "models"
BASE_MODEL = "google/flan-t5-small"

def load_dataset(data_path):
    """Load dataset from JSONL file."""
    examples = []
    with open(data_path, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                examples.append(json.loads(line))
    return examples

def build_dataset(data_path):
    """Build dataset for training."""
    raw = load_dataset(data_path)

    inputs = []
    targets = []

    for ex in raw:
        instruction = ex["instruction"]
        inp = ex["input"]
        # For workflow, output is already a string
        # For grounded, output is also a string
        out = ex["output"]

        prompt = f"{instruction}\n\nInput: {inp}\n\nOutput:"
        inputs.append(prompt)
        targets.append(out)

    return Dataset.from_dict({"input": inputs, "target": targets})

def train_model(model_name, data_path, output_path):
    """Train a single model on the given dataset."""
    logger.info(f"Training {model_name}...")
    logger.info(f"Loading base model: {BASE_MODEL}")
    
    tokenizer = T5Tokenizer.from_pretrained(BASE_MODEL)
    model = T5ForConditionalGeneration.from_pretrained(BASE_MODEL)

    logger.info(f"Loading dataset from {data_path}")
    dataset = build_dataset(data_path)
    logger.info(f"Dataset size: {len(dataset)} examples")

    def tokenize(batch):
        model_inputs = tokenizer(
            batch["input"],
            padding="max_length",
            truncation=True,
            max_length=512
        )

        labels = tokenizer(
            text_target=batch["target"],
            padding="max_length",
            truncation=True,
            max_length=512
        )

        model_inputs["labels"] = labels["input_ids"]
        return model_inputs

    tokenized = dataset.map(
        tokenize,
        batched=True,
        remove_columns=dataset.column_names
    )

    args = TrainingArguments(
        output_dir=output_path,
        num_train_epochs=3,
        per_device_train_batch_size=4,
        learning_rate=5e-5,
        logging_steps=10,
        save_total_limit=1,
        report_to="none"
    )

    trainer = Trainer(
        model=model,
        args=args,
        train_dataset=tokenized,
        data_collator=DataCollatorForSeq2Seq(tokenizer, model=model)
    )

    logger.info(f"Starting training for {model_name}...")
    trainer.train()

    final_path = os.path.join(OUTPUT_DIR, output_path)
    os.makedirs(final_path, exist_ok=True)
    
    model.save_pretrained(final_path)
    tokenizer.save_pretrained(final_path)

    logger.info(f"{model_name} training complete. Saved to {final_path}")

def main():
    """Train both workflow and grounded models."""
    logger.info("=" * 60)
    logger.info("Starting dual model training pipeline")
    logger.info("=" * 60)
    
    # Train workflow model
    logger.info("\n" + "=" * 60)
    train_model(
        model_name="workflow_model",
        data_path=WORKFLOW_DATA_PATH,
        output_path="workflow_model"
    )
    
    # Train grounded model
    logger.info("\n" + "=" * 60)
    train_model(
        model_name="grounded_model",
        data_path=GROUNDED_DATA_PATH,
        output_path="grounded_model"
    )
    
    logger.info("\n" + "=" * 60)
    logger.info("All training complete!")
    logger.info(f"Workflow model: {os.path.join(OUTPUT_DIR, 'workflow_model')}")
    logger.info(f"Grounded model: {os.path.join(OUTPUT_DIR, 'grounded_model')}")
    logger.info("=" * 60)

if __name__ == "__main__":
    main()
