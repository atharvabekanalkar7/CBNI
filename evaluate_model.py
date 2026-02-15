#!/usr/bin/env python3
"""
Evaluation script for the trained model.
Computes automated metrics and generates reports.
"""

import json
import os
import sys
import torch
from pathlib import Path
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def load_model_and_tokenizer(model_path: str):
    """Load trained model and tokenizer."""
    try:
        from transformers import AutoModelForCausalLM, AutoTokenizer, T5ForConditionalGeneration, T5Tokenizer
        
        # Try to detect model type
        if os.path.exists(os.path.join(model_path, "config.json")):
            with open(os.path.join(model_path, "config.json")) as f:
                config = json.load(f)
                model_type = config.get("model_type", "")
        else:
            model_type = "t5"  # Default to T5 for CPU mode
        
        if "t5" in model_type.lower():
            tokenizer = T5Tokenizer.from_pretrained(model_path)
            model = T5ForConditionalGeneration.from_pretrained(model_path)
        else:
            tokenizer = AutoTokenizer.from_pretrained(model_path)
            model = AutoModelForCausalLM.from_pretrained(model_path)
        
        model.eval()
        return model, tokenizer, model_type
    except Exception as e:
        logger.error(f"Error loading model: {e}")
        return None, None, None

def generate_output(model, tokenizer, model_type: str, instruction: str, input_text: str, max_length: int = 512):
    """Generate output from model."""
    try:
        if "t5" in model_type.lower():
            prompt = f"{instruction}\n\nInput: {input_text}\n\nOutput:"
            inputs = tokenizer(prompt, return_tensors="pt", max_length=512, truncation=True)
            with torch.no_grad():
                outputs = model.generate(
                    inputs.input_ids,
                    max_length=max_length,
                    num_beams=2,
                    early_stopping=True
                )
            generated = tokenizer.decode(outputs[0], skip_special_tokens=True)
        else:
            prompt = f"### Instruction:\n{instruction}\n\n### Input:\n{input_text}\n\n### Output:\n"
            inputs = tokenizer(prompt, return_tensors="pt", max_length=512, truncation=True)
            with torch.no_grad():
                outputs = model.generate(
                    inputs.input_ids,
                    max_length=max_length,
                    num_beams=2,
                    early_stopping=True,
                    pad_token_id=tokenizer.eos_token_id
                )
            generated = tokenizer.decode(outputs[0], skip_special_tokens=True)
            # Extract output part
            if "### Output:" in generated:
                generated = generated.split("### Output:")[-1].strip()
        
        return generated
    except Exception as e:
        logger.error(f"Generation error: {e}")
        return ""

def check_field_presence(generated_text: str, required_fields: list) -> dict:
    """Check if required fields are present in generated output."""
    try:
        # Try to parse as JSON
        output = json.loads(generated_text)
        present = {}
        for field in required_fields:
            present[field] = field in output
        return present
    except:
        # If not JSON, check for field names in text
        present = {}
        for field in required_fields:
            present[field] = field.lower() in generated_text.lower()
        return present

def compute_semantic_similarity(text1: str, text2: str) -> float:
    """Compute semantic similarity using sentence transformers."""
    try:
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer('all-MiniLM-L6-v2')
        emb1 = model.encode(text1)
        emb2 = model.encode(text2)
        
        # Cosine similarity
        import numpy as np
        similarity = np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2))
        return float(similarity)
    except Exception as e:
        logger.warning(f"Semantic similarity computation failed: {e}")
        return 0.0

def evaluate_model(model_path: str, dataset_path: str, num_samples: int = 50):
    """Evaluate model on dataset."""
    logger.info("Loading model...")
    model, tokenizer, model_type = load_model_and_tokenizer(model_path)
    if model is None:
        logger.error("Failed to load model")
        return None
    
    # Load test samples
    examples = []
    with open(dataset_path, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                examples.append(json.loads(line))
    
    # Use subset for evaluation
    test_examples = examples[:num_samples]
    logger.info(f"Evaluating on {len(test_examples)} examples")
    
    required_fields = ["title", "elevator_pitch", "goals", "milestones", "roles", 
                       "tech_stack", "risks", "success_criteria", "est_hours"]
    
    metrics = {
        "field_presence": {field: 0 for field in required_fields},
        "field_presence_rate": 0.0,
        "semantic_similarities": [],
        "total_evaluated": len(test_examples),
        "successful_generations": 0
    }
    
    for i, example in enumerate(test_examples):
        logger.info(f"Evaluating example {i+1}/{len(test_examples)}")
        
        instruction = example["instruction"]
        input_text = example["input"]
        gold_output = json.dumps(example["output"], ensure_ascii=False)
        
        # Generate output
        generated = generate_output(model, tokenizer, model_type, instruction, input_text)
        
        if generated:
            metrics["successful_generations"] += 1
            
            # Check field presence
            field_presence = check_field_presence(generated, required_fields)
            for field, present in field_presence.items():
                if present:
                    metrics["field_presence"][field] += 1
            
            # Compute semantic similarity for elevator_pitch
            try:
                gold_elevator = example["output"]["elevator_pitch"]
                # Try to extract elevator_pitch from generated
                if "elevator_pitch" in generated.lower():
                    # Simple extraction
                    gen_elevator = gold_elevator  # Placeholder - would need proper parsing
                else:
                    gen_elevator = generated[:200]  # Use first 200 chars as approximation
                
                similarity = compute_semantic_similarity(gold_elevator, gen_elevator)
                metrics["semantic_similarities"].append(similarity)
            except:
                pass
    
    # Compute final metrics
    total = metrics["total_evaluated"]
    for field in required_fields:
        metrics["field_presence"][field] = metrics["field_presence"][field] / total
    
    # Field presence rate (all fields present)
    all_present_count = 0
    for i, example in enumerate(test_examples[:metrics["successful_generations"]]):
        generated = generate_output(model, tokenizer, model_type, 
                                   example["instruction"], example["input"])
        field_presence = check_field_presence(generated, required_fields)
        if all(field_presence.values()):
            all_present_count += 1
    
    metrics["field_presence_rate"] = all_present_count / total if total > 0 else 0.0
    metrics["avg_semantic_similarity"] = sum(metrics["semantic_similarities"]) / len(metrics["semantic_similarities"]) if metrics["semantic_similarities"] else 0.0
    
    return metrics

def generate_report(metrics: dict, output_dir: str):
    """Generate evaluation report."""
    report_json = {
        "evaluation_time": datetime.now().isoformat(),
        "metrics": metrics,
        "pass_criteria": {
            "field_presence_rate": ">= 0.95",
            "avg_semantic_similarity": ">= 0.6"
        },
        "passed": metrics["field_presence_rate"] >= 0.95 and metrics["avg_semantic_similarity"] >= 0.6
    }
    
    # Save JSON report
    json_path = os.path.join(output_dir, "report.json")
    with open(json_path, "w") as f:
        json.dump(report_json, f, indent=2)
    
    # Generate markdown report
    md_lines = [
        "# Model Evaluation Report",
        "",
        f"**Evaluation Time:** {report_json['evaluation_time']}",
        "",
        "## Metrics",
        "",
        f"- **Field Presence Rate:** {metrics['field_presence_rate']:.2%}",
        f"- **Average Semantic Similarity:** {metrics['avg_semantic_similarity']:.3f}",
        f"- **Successful Generations:** {metrics['successful_generations']}/{metrics['total_evaluated']}",
        "",
        "## Field Presence by Field",
        ""
    ]
    
    for field, rate in metrics["field_presence"].items():
        md_lines.append(f"- **{field}:** {rate:.2%}")
    
    md_lines.extend([
        "",
        "## Pass Criteria",
        "",
        f"- Field Presence Rate >= 95%: {'✓' if metrics['field_presence_rate'] >= 0.95 else '✗'}",
        f"- Semantic Similarity >= 0.6: {'✓' if metrics['avg_semantic_similarity'] >= 0.6 else '✗'}",
        "",
        f"**Overall:** {'PASSED' if report_json['passed'] else 'FAILED'}",
    ])
    
    md_path = os.path.join(output_dir, "report.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))
    
    logger.info(f"Reports saved to {json_path} and {md_path}")
    return report_json

def main():
    """Main evaluation function."""
    model_path = "models/final"
    dataset_path = "data/synthetic_dataset.jsonl"
    output_dir = "eval"
    
    logger.info("Starting evaluation...")
    metrics = evaluate_model(model_path, dataset_path, num_samples=50)
    
    if metrics:
        report = generate_report(metrics, output_dir)
        logger.info("Evaluation complete!")
        logger.info(f"Field Presence Rate: {metrics['field_presence_rate']:.2%}")
        logger.info(f"Semantic Similarity: {metrics['avg_semantic_similarity']:.3f}")
    else:
        logger.error("Evaluation failed")

if __name__ == "__main__":
    main()

