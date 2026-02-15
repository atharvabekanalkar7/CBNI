#!/usr/bin/env python3
"""
Query Router - Determines which model to use based on query content.
Routes to grounded_model for factual lookups, workflow_model for guidance.
"""

import logging
import re

logger = logging.getLogger(__name__)

# Keywords that indicate factual lookup (route to grounded model)
GROUNDED_KEYWORDS = [
    "attendance",
    "status",
    "lookup",
    "record",
    "what is",
    "who",
    "which",
    "id number",
    "case number",
    "check",
    "find",
    "search",
    "query",
    "information",
    "details",
    "track",
    "tracking",
    "location",
    "where is",
    "when",
    "how much",
    "how many",
]

def route_query(query: str) -> str:
    """
    Route query to appropriate model.
    
    Args:
        query: User query string
        
    Returns:
        "grounded" or "workflow"
    """
    query_lower = query.lower().strip()
    
    # Check for grounded keywords
    for keyword in GROUNDED_KEYWORDS:
        if keyword in query_lower:
            logger.info(f"Routing to grounded_model: keyword '{keyword}' found")
            return "grounded"
    
    # Default to workflow for guidance queries
    logger.info("Routing to workflow_model: no grounded keywords found")
    return "workflow"

def is_grounded_query(query: str) -> bool:
    """Check if query should be routed to grounded model."""
    return route_query(query) == "grounded"

