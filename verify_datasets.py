#!/usr/bin/env python3
"""Quick verification of dataset sizes."""
import json

# Count workflow examples
with open("data/workflow_dataset.jsonl", "r", encoding="utf-8") as f:
    workflow_count = sum(1 for line in f if line.strip())

# Count grounded examples and refusals
refusal_count = 0
with open("data/grounded_dataset.jsonl", "r", encoding="utf-8") as f:
    for line in f:
        if line.strip():
            ex = json.loads(line)
            if ex["output"].strip() == "No record found.":
                refusal_count += 1

grounded_count = sum(1 for _ in open("data/grounded_dataset.jsonl") if _.strip())

print(f"Workflow dataset: {workflow_count} examples")
print(f"Grounded dataset: {grounded_count} examples")
print(f"Refusal examples: {refusal_count} ({refusal_count/grounded_count*100:.1f}%)")

if 150 <= workflow_count <= 200:
    print("[OK] Workflow dataset size OK")
else:
    print("[FAIL] Workflow dataset size out of range")

if 150 <= grounded_count <= 200:
    print("[OK] Grounded dataset size OK")
else:
    print("[FAIL] Grounded dataset size out of range")

if refusal_count >= grounded_count * 0.25:
    print("[OK] Refusal percentage adequate")
else:
    print("[FAIL] Refusal percentage too low")

