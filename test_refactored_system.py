#!/usr/bin/env python3
"""
Test suite for refactored CBNI system.
Tests routing, refusal behavior, and workflow guidance.
"""

import sys
import os
import json
import requests
import time

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from query_router import route_query

BASE_URL = "http://localhost:8000"

def test_route_decision():
    """Test query routing logic."""
    print("\n" + "=" * 60)
    print("TEST 1: Query Routing")
    print("=" * 60)
    
    test_cases = [
        ("What is my attendance?", "grounded"),
        ("Check my complaint status", "grounded"),
        ("I lost my ID card", "workflow"),
        ("How to appeal attendance?", "workflow"),
        ("Lookup my record", "grounded"),
        ("What is the status?", "grounded"),
        ("I need help with hostel issues", "workflow"),
        ("Where is the admin block?", "grounded"),
    ]
    
    passed = 0
    failed = 0
    
    for query, expected_route in test_cases:
        actual_route = route_query(query)
        if actual_route == expected_route:
            print(f"  [PASS] '{query}' -> {actual_route}")
            passed += 1
        else:
            print(f"  [FAIL] '{query}' -> {actual_route} (expected {expected_route})")
            failed += 1
    
    print(f"\nRouting tests: {passed} passed, {failed} failed")
    return failed == 0

def test_attendance_unknown():
    """Test that unknown attendance queries return refusal."""
    print("\n" + "=" * 60)
    print("TEST 2: Attendance Unknown (Refusal)")
    print("=" * 60)
    
    try:
        response = requests.post(
            f"{BASE_URL}/generate",
            json={
                "description": "What is my attendance?",
                "title": "Attendance Check"
            },
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            answer = data.get("answer", "").lower()
            route = data.get("metadata", {}).get("route", "")
            
            print(f"  Query: 'What is my attendance?'")
            print(f"  Route: {route}")
            print(f"  Response: {data.get('answer', '')[:100]}...")
            
            # Check for refusal indicators
            refusal_indicators = ["no record found", "insufficient information", "not available"]
            has_refusal = any(indicator in answer for indicator in refusal_indicators)
            
            if route == "grounded" and has_refusal:
                print(f"  [PASS] Correctly refused unknown attendance query")
                return True
            else:
                print(f"  [FAIL] Expected refusal but got: {answer[:100]}")
                return False
        else:
            print(f"  [FAIL] Server returned status {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"  [SKIP] Server not running at {BASE_URL}")
        print(f"  Start server with: python server/app.py")
        return None
    except Exception as e:
        print(f"  [ERROR] {e}")
        return False

def test_lost_id_workflow():
    """Test that lost ID queries return workflow guidance."""
    print("\n" + "=" * 60)
    print("TEST 3: Lost ID (Workflow Guidance)")
    print("=" * 60)
    
    try:
        response = requests.post(
            f"{BASE_URL}/generate",
            json={
                "description": "I lost my student ID card and need to replace it.",
                "title": "Lost ID Card"
            },
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            answer = data.get("answer", "")
            route = data.get("metadata", {}).get("route", "")
            
            print(f"  Query: 'I lost my student ID card'")
            print(f"  Route: {route}")
            print(f"  Response: {answer[:200]}...")
            
            # Check for step-by-step guidance
            has_steps = any(marker in answer for marker in ["1.", "2.", "Step", "step"])
            has_guidance = len(answer) > 50 and not "no record found" in answer.lower()
            
            if route == "workflow" and (has_steps or has_guidance):
                print(f"  [PASS] Correctly provided workflow guidance")
                return True
            else:
                print(f"  [FAIL] Expected workflow guidance but got: {answer[:100]}")
                return False
        else:
            print(f"  [FAIL] Server returned status {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"  [SKIP] Server not running at {BASE_URL}")
        return None
    except Exception as e:
        print(f"  [ERROR] {e}")
        return False

def test_complaint_lookup():
    """Test complaint status lookup."""
    print("\n" + "=" * 60)
    print("TEST 4: Complaint Lookup")
    print("=" * 60)
    
    try:
        response = requests.post(
            f"{BASE_URL}/generate",
            json={
                "description": "What is the status of my complaint?",
                "title": "Complaint Status"
            },
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            answer = data.get("answer", "").lower()
            route = data.get("metadata", {}).get("route", "")
            
            print(f"  Query: 'What is the status of my complaint?'")
            print(f"  Route: {route}")
            print(f"  Response: {data.get('answer', '')[:100]}...")
            
            # Should route to grounded and likely refuse (no context provided)
            if route == "grounded":
                print(f"  [PASS] Correctly routed to grounded model")
                return True
            else:
                print(f"  [FAIL] Expected grounded route but got {route}")
                return False
        else:
            print(f"  [FAIL] Server returned status {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"  [SKIP] Server not running at {BASE_URL}")
        return None
    except Exception as e:
        print(f"  [ERROR] {e}")
        return False

def test_server_health():
    """Test server health endpoint."""
    print("\n" + "=" * 60)
    print("TEST 0: Server Health Check")
    print("=" * 60)
    
    try:
        response = requests.get(f"{BASE_URL}/", timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            print(f"  Server status: {data.get('status', 'unknown')}")
            print(f"  Workflow model loaded: {data.get('workflow_model_loaded', False)}")
            print(f"  Grounded model loaded: {data.get('grounded_model_loaded', False)}")
            
            if data.get('status') == 'running':
                print(f"  [PASS] Server is running")
                return True
            else:
                print(f"  [FAIL] Server status is not 'running'")
                return False
        else:
            print(f"  [FAIL] Server returned status {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"  [SKIP] Server not running at {BASE_URL}")
        print(f"  Start server with: python server/app.py")
        return None
    except Exception as e:
        print(f"  [ERROR] {e}")
        return False

def main():
    """Run all tests."""
    print("\n" + "=" * 60)
    print("CBNI Refactored System Test Suite")
    print("=" * 60)
    
    results = []
    
    # Test 0: Server health
    health_result = test_server_health()
    results.append(("Server Health", health_result))
    
    # Test 1: Routing (always runs, doesn't need server)
    routing_result = test_route_decision()
    results.append(("Query Routing", routing_result))
    
    # Tests 2-4: Require server
    if health_result:
        results.append(("Attendance Unknown", test_attendance_unknown()))
        results.append(("Lost ID Workflow", test_lost_id_workflow()))
        results.append(("Complaint Lookup", test_complaint_lookup()))
    else:
        print("\n  Skipping server-dependent tests (server not running)")
        results.append(("Attendance Unknown", None))
        results.append(("Lost ID Workflow", None))
        results.append(("Complaint Lookup", None))
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result is True)
    failed = sum(1 for _, result in results if result is False)
    skipped = sum(1 for _, result in results if result is None)
    
    for test_name, result in results:
        if result is True:
            status = "[PASS]"
        elif result is False:
            status = "[FAIL]"
        else:
            status = "[SKIP]"
        print(f"  {status} {test_name}")
    
    print(f"\nTotal: {passed} passed, {failed} failed, {skipped} skipped")
    
    if failed == 0:
        print("\n[SUCCESS] All tests passed!")
        return 0
    else:
        print(f"\n[FAILURE] {failed} test(s) failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())

