#!/usr/bin/env python3
"""
Quick demo script for inference using prompt template (fallback mode).
This can be used if model training hasn't been completed yet.
"""

import json
import sys
from pathlib import Path

def load_prompt_template():
    """Load the structured prompt template."""
    template_path = Path(__file__).parent / "templates" / "structured_prompt.txt"
    if template_path.exists():
        with open(template_path, "r", encoding="utf-8") as f:
            return f.read()
    return None

def demo_inference():
    """Run a demo inference."""
    print("=" * 60)
    print("Campus Bureaucracy Navigation - Demo Inference")
    print("=" * 60)
    print()
    
    # Load template
    template = load_prompt_template()
    if not template:
        print("ERROR: Prompt template not found!")
        print("Expected: templates/structured_prompt.txt")
        return
    
    # Example input
    example_input = "I lost my student ID two days before final exams; I need to sit for the exam tomorrow but don't have the card."
    
    print("Example Input:")
    print(f"  {example_input}")
    print()
    
    # Format prompt
    prompt = template.format(INPUT_TEXT=example_input)
    
    print("Generated Prompt (first 500 chars):")
    print(prompt[:500] + "...")
    print()
    
    print("=" * 60)
    print("NOTE: This is a prompt template demonstration.")
    print("For actual inference, you need:")
    print("  1. A trained model (run train_model.py)")
    print("  2. Or use the FastAPI server (cd server && python app.py)")
    print("=" * 60)
    
    # Try to load model if available
    model_path = Path(__file__).parent / "models" / "final"
    if model_path.exists():
        print()
        print("Model found! Attempting to load...")
        try:
            import torch
            from transformers import AutoModelForCausalLM, AutoTokenizer, T5ForConditionalGeneration, T5Tokenizer
            
            # Detect model type
            config_path = model_path / "config.json"
            if config_path.exists():
                with open(config_path) as f:
                    config = json.load(f)
                    model_type = config.get("model_type", "t5")
            else:
                model_type = "t5"
            
            if "t5" in model_type.lower():
                tokenizer = T5Tokenizer.from_pretrained(str(model_path))
                model = T5ForConditionalGeneration.from_pretrained(str(model_path))
            else:
                tokenizer = AutoTokenizer.from_pretrained(str(model_path))
                model = AutoModelForCausalLM.from_pretrained(str(model_path))
            
            model.eval()
            print("✓ Model loaded successfully!")
            print()
            print("Generating output...")
            
            # Generate
            instruction = "Given the student issue input, produce a structured execution plan."
            if "t5" in model_type.lower():
                prompt_text = f"{instruction}\n\nInput: {example_input}\n\nOutput:"
                inputs = tokenizer(prompt_text, return_tensors="pt", max_length=512, truncation=True)
                with torch.no_grad():
                    outputs = model.generate(
                        inputs.input_ids,
                        max_length=512,
                        num_beams=2,
                        early_stopping=True
                    )
                generated = tokenizer.decode(outputs[0], skip_special_tokens=True)
            else:
                prompt_text = f"### Instruction:\n{instruction}\n\n### Input:\n{example_input}\n\n### Output:\n"
                inputs = tokenizer(prompt_text, return_tensors="pt", max_length=512, truncation=True)
                with torch.no_grad():
                    outputs = model.generate(
                        inputs.input_ids,
                        max_length=512,
                        num_beams=2,
                        early_stopping=True,
                        pad_token_id=tokenizer.eos_token_id if tokenizer.eos_token_id else tokenizer.pad_token_id
                    )
                generated = tokenizer.decode(outputs[0], skip_special_tokens=True)
                if "### Output:" in generated:
                    generated = generated.split("### Output:")[-1].strip()
            
            print("Generated Output:")
            print("-" * 60)
            print(generated)
            print("-" * 60)
            
            # Try to parse as JSON
            try:
                output_json = json.loads(generated)
                print()
                print("✓ Valid JSON output!")
                print(f"  Title: {output_json.get('title', 'N/A')}")
                print(f"  Goals: {len(output_json.get('goals', []))} goals")
                print(f"  Milestones: {len(output_json.get('milestones', []))} milestones")
            except:
                print()
                print("⚠ Output is not valid JSON (may need post-processing)")
                
        except Exception as e:
            print(f"✗ Error loading model: {e}")
            print("  This is expected if training hasn't been completed.")
    else:
        print()
        print("Model not found. To use this demo with actual inference:")
        print("  1. Run: python train_model.py")
        print("  2. Then run this script again")

if __name__ == "__main__":
    demo_inference()

