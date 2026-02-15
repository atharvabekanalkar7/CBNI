#!/usr/bin/env python3
"""
FastAPI inference server for Campus Bureaucracy Navigation SLM.
Refactored to use dual models: workflow_model and grounded_model.
"""

import json
import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
import sys
import torch
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel
from typing import Optional
import logging

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from query_router import route_query

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Campus Bureaucracy Navigation API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global models and tokenizers
workflow_model = None
workflow_tokenizer = None
grounded_model = None
grounded_tokenizer = None
model_type = None

class GenerateRequest(BaseModel):
    title: Optional[str] = None
    description: str
    team_size: Optional[int] = None
    timeframe_weeks: Optional[int] = None
    constraints: Optional[str] = None

class GenerateResponse(BaseModel):
    answer: str
    metadata: Optional[dict] = None

def load_models():
    """Load both workflow and grounded models on startup."""
    global workflow_model, workflow_tokenizer, grounded_model, grounded_tokenizer, model_type
    
    base_path = os.path.join(os.path.dirname(__file__), "..", "models")
    
    try:
        from transformers import T5ForConditionalGeneration, T5Tokenizer
        
        # Load workflow model
        workflow_path = os.path.join(base_path, "workflow_model")
        if os.path.exists(workflow_path):
            logger.info(f"Loading workflow model from {workflow_path}")
            workflow_tokenizer = T5Tokenizer.from_pretrained(workflow_path)
            workflow_model = T5ForConditionalGeneration.from_pretrained(workflow_path)
            workflow_model.eval()
            logger.info("Workflow model loaded successfully")
        else:
            logger.warning(f"Workflow model not found at {workflow_path}")
        
        # Load grounded model
        grounded_path = os.path.join(base_path, "grounded_model")
        if os.path.exists(grounded_path):
            logger.info(f"Loading grounded model from {grounded_path}")
            grounded_tokenizer = T5Tokenizer.from_pretrained(grounded_path)
            grounded_model = T5ForConditionalGeneration.from_pretrained(grounded_path)
            grounded_model.eval()
            logger.info("Grounded model loaded successfully")
        else:
            logger.warning(f"Grounded model not found at {grounded_path}")
        
        model_type = "t5"
        
        # Move to GPU if available
        if torch.cuda.is_available():
            if workflow_model:
                workflow_model.cuda()
            if grounded_model:
                grounded_model.cuda()
            logger.info("Models moved to GPU")
        
    except Exception as e:
        logger.error(f"Error loading models: {e}")
        workflow_model = None
        workflow_tokenizer = None
        grounded_model = None
        grounded_tokenizer = None
        model_type = None

def generate_workflow_response(issue: str) -> str:
    """Generate workflow guidance using workflow model."""
    if workflow_model is None or workflow_tokenizer is None:
        logger.warning("Workflow model not loaded, returning fallback")
        return ""
    
    try:
        prompt = f"Provide step-by-step guidance. Do not invent records.\n\nInput: {issue}\n\nOutput:"
        
        inputs = workflow_tokenizer(prompt, return_tensors="pt", max_length=512, truncation=True)
        
        if torch.cuda.is_available():
            inputs = {k: v.cuda() for k, v in inputs.items()}
        
        with torch.no_grad():
            outputs = workflow_model.generate(
                inputs.input_ids,
                max_length=256,
                num_beams=2,
                do_sample=False,
                temperature=0.1,
                top_p=0.9,
                repetition_penalty=1.2,
                length_penalty=1.0,
                early_stopping=True,
                pad_token_id=workflow_tokenizer.pad_token_id
            )
        
        generated = workflow_tokenizer.decode(outputs[0], skip_special_tokens=True)
        return generated.strip()
        
    except Exception as e:
        logger.error(f"Workflow generation error: {e}")
        return ""

def generate_grounded_response(context: str, question: str) -> str:
    """Generate grounded response using grounded model."""
    if grounded_model is None or grounded_tokenizer is None:
        logger.warning("Grounded model not loaded, returning fallback")
        return "No record found or insufficient information."
    
    try:
        prompt = f"Answer only using context. If missing say No record found.\n\nInput: Context: {context} Question: {question}\n\nOutput:"
        
        inputs = grounded_tokenizer(prompt, return_tensors="pt", max_length=512, truncation=True)
        
        if torch.cuda.is_available():
            inputs = {k: v.cuda() for k, v in inputs.items()}
        
        with torch.no_grad():
            outputs = grounded_model.generate(
                inputs.input_ids,
                max_length=128,
                num_beams=2,
                do_sample=False,
                temperature=0.1,
                top_p=0.9,
                repetition_penalty=1.2,
                length_penalty=1.0,
                early_stopping=True,
                pad_token_id=grounded_tokenizer.pad_token_id
            )
        
        generated = grounded_tokenizer.decode(outputs[0], skip_special_tokens=True)
        return generated.strip()
        
    except Exception as e:
        logger.error(f"Grounded generation error: {e}")
        return "No record found or insufficient information."

def validate_response(response: str, mode: str, context: Optional[str] = None) -> str:
    """
    Validate and sanitize response.
    
    Args:
        response: Generated response
        mode: "workflow" or "grounded"
        context: Optional context for grounded mode validation
        
    Returns:
        Validated response
    """
    if not response or len(response.strip()) < 5:
        if mode == "grounded":
            return "No record found or insufficient information."
        return "Unable to generate guidance. Please try rephrasing your question."
    
    # For grounded mode, check if answer is in context
    if mode == "grounded" and context:
        response_lower = response.lower()
        context_lower = context.lower()
        
        # If response doesn't contain "no record found" and context doesn't contain key info
        if "no record found" not in response_lower:
            # Simple check: if response mentions specific details not in context, it might be hallucinated
            # Extract key terms from response
            response_terms = set(response_lower.split())
            context_terms = set(context_lower.split())
            
            # If response has many unique terms not in context, be cautious
            unique_terms = response_terms - context_terms
            if len(unique_terms) > 10:  # Threshold for potential hallucination
                logger.warning("Potential hallucination detected, returning refusal")
                return "No record found or insufficient information."
    
    # Reject speculative language
    speculative_words = ["maybe", "probably", "might be", "could be", "perhaps", "likely"]
    response_lower = response.lower()
    for word in speculative_words:
        if word in response_lower:
            logger.warning(f"Speculative language detected: {word}")
            if mode == "grounded":
                return "No record found or insufficient information."
            # For workflow, just remove speculative phrases
            response = response.replace(word, "").replace("  ", " ").strip()
    
    return response

@app.on_event("startup")
async def startup_event():
    """Load models on startup."""
    load_models()

@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Campus Bureaucracy Navigation API",
        "status": "running",
        "workflow_model_loaded": workflow_model is not None,
        "grounded_model_loaded": grounded_model is not None
    }

@app.post("/generate", response_model=GenerateResponse)
async def generate(request: GenerateRequest):
    """Generate step-by-step guidance or factual answer based on query type."""
    try:
        input_text = request.description.strip()
        
        if not input_text:
            return GenerateResponse(
                answer="Please describe your issue so I can help you.",
                metadata={"model_used": "fallback", "error": "empty_input", "route": "none"}
            )
        
        if request.title:
            input_text = f"{request.title}: {input_text}"
        
        # Safety Checks for Emergency Keywords
        safety_keywords = ['harassment', 'injury', 'violence', 'emergency', 'suicide', 'assault', 'threat']
        if any(keyword in input_text.lower() for keyword in safety_keywords):
            safety_response = """1. IMPROVED SAFETY: This sounds like an emergency or serious incident.
2. Contact Campus Security immediately.
3. If you are in immediate danger, call emergency services (112 or 100).
4. Go to the nearest safe location or security post.
5. Report the incident to the Dean of Students or Hostel Warden once you are safe."""
            return GenerateResponse(
                answer=safety_response,
                metadata={"model_used": "safety_override", "route": "safety"}
            )
        
        # Route query
        route = route_query(input_text)
        logger.info(f"Query routed to: {route}")
        
        # Generate response based on route
        if route == "grounded":
            # For grounded queries, we need context
            # In a real system, this would come from a database
            # For now, we'll use a placeholder context or generate without it
            # The model should still learn to refuse when context is missing
            
            # Try to extract what they're looking for
            # This is a simplified version - in production, you'd query a database
            context = "No records available in the system."
            question = input_text
            
            answer = generate_grounded_response(context, question)
            answer = validate_response(answer, "grounded", context)
            
            model_used = "grounded_model" if grounded_model is not None else "fallback"
            
        else:  # workflow
            answer = generate_workflow_response(input_text)
            answer = validate_response(answer, "workflow")
            
            model_used = "workflow_model" if workflow_model is not None else "fallback"
        
        # Fallback if answer is empty
        if not answer or len(answer.strip()) < 10:
            if route == "grounded":
                answer = "No record found or insufficient information."
            else:
                answer = "Unable to generate guidance. Please try rephrasing your question."
            model_used = "fallback"
        
        # Log response metadata
        logger.info(f"Route: {route}, Model: {model_used}, Response length: {len(answer)}")
        
        return GenerateResponse(
            answer=answer,
            metadata={
                "model_used": model_used,
                "route": route,
                "response_length": len(answer)
            }
        )
    
    except Exception as e:
        logger.error(f"Error in generate endpoint: {e}")
        return GenerateResponse(
            answer="Something went wrong. Please try again.",
            metadata={"model_used": "fallback", "error": str(e), "route": "error"}
        )

if __name__ == "__main__":
    import uvicorn
    import argparse
    
    parser = argparse.ArgumentParser()
    parser.add_argument("--local-only", action="store_true", help="Bind to 127.0.0.1 only")
    parser.add_argument("--port", type=int, default=8000, help="Port to run on")
    args = parser.parse_args()
    
    host = "127.0.0.1" if args.local_only else "0.0.0.0"
    uvicorn.run(app, host=host, port=args.port)
