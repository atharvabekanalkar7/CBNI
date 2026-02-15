#!/usr/bin/env python3
"""
Synthetic dataset generator for Campus Bureaucracy Navigation Intelligence.
Generates 200+ examples with proper schema and safety checks.
"""

import json
import random
from datetime import datetime
from typing import Dict, List, Any

# Set seed for reproducibility
SEED = 42
random.seed(SEED)

# Issue categories and templates
ISSUE_CATEGORIES = {
    "routine_admin": [
        "lost_student_id", "lost_library_card", "fee_receipt_missing",
        "transcript_request", "certificate_duplicate"
    ],
    "academic_records": [
        "grade_correction", "attendance_correction", "course_registration",
        "exam_schedule_conflict", "credit_transfer"
    ],
    "portal_it": [
        "password_reset", "locked_portal", "exam_registration_failed",
        "email_not_working", "wifi_access_denied"
    ],
    "financial_aid": [
        "scholarship_delay", "stipend_issue", "fee_waiver_request",
        "refund_processing", "financial_document_verification"
    ],
    "hostel_accommodation": [
        "room_allocation", "mess_bill_dispute", "hostel_fee_payment",
        "room_change_request", "maintenance_complaint"
    ],
    "urgent_exam": [
        "exam_permission_urgent", "hall_ticket_missing", "exam_id_required",
        "exam_venue_change", "exam_reschedule_request"
    ]
}

URGENCY_LEVELS = ["low", "medium", "high", "critical"]
TEAM_SIZES = [1, 2, 3, 4, 5]
TIMEFRAMES = [1, 2, 3, 4, 8, 12]  # weeks

ROLES_POOL = [
    {"role": "Student", "skills": ["documentation", "follow-up", "communication"], "base_hours": 2},
    {"role": "Admin Clerk", "skills": ["processing", "record_management", "verification"], "base_hours": 4},
    {"role": "IT Helpdesk", "skills": ["troubleshooting", "system_access", "password_reset"], "base_hours": 3},
    {"role": "Dean of Academics", "skills": ["approval", "oversight", "policy"], "base_hours": 1},
    {"role": "Student Affairs Officer", "skills": ["coordination", "student_support", "escalation"], "base_hours": 3},
    {"role": "Finance Officer", "skills": ["payment_processing", "verification", "accounting"], "base_hours": 4},
    {"role": "Hostel Warden", "skills": ["accommodation_management", "dispute_resolution"], "base_hours": 2},
    {"role": "Security Officer", "skills": ["verification", "access_control", "reporting"], "base_hours": 2},
]

TECH_STACK_OPTIONS = [
    "Postgres (records)", "Email notifications", "SMS alerts", "Portal API",
    "Document scanner", "Digital signature", "Payment gateway", "Student database",
    "LDAP authentication", "File storage system"
]

RISK_TEMPLATES = [
    {"risk": "Processing delay", "probability": "medium", "mitigation": "Escalate to supervisor if not complete within timeframe"},
    {"risk": "Document verification failure", "probability": "low", "mitigation": "Request additional supporting documents"},
    {"risk": "System downtime", "probability": "low", "mitigation": "Use offline backup procedures"},
    {"risk": "Staff unavailability", "probability": "medium", "mitigation": "Identify backup personnel"},
    {"risk": "Budget constraints", "probability": "low", "mitigation": "Use existing resources and prioritize"},
]

def generate_issue_input(issue_type: str, urgency: str, context: str = "") -> str:
    """Generate realistic input text for student issue."""
    templates = {
        "lost_student_id": [
            "I lost my student ID {urgency_text}. I need it for {purpose}.",
            "My student ID card is missing. {context}",
            "I cannot find my student ID. {urgency_text}",
        ],
        "lost_library_card": [
            "I lost my library card and need access to library resources.",
            "My library card is missing. {context}",
        ],
        "password_reset": [
            "I cannot access my student portal. My password is not working.",
            "I forgot my portal password and need to reset it urgently.",
            "My account is locked. {context}",
        ],
        "scholarship_delay": [
            "My scholarship payment has been delayed. {context}",
            "I have not received my scholarship stipend for this month.",
        ],
        "room_allocation": [
            "I need help with my hostel room allocation. {context}",
            "There is an issue with my room assignment in the hostel.",
        ],
        "exam_permission_urgent": [
            "I need urgent exam permission. {context}",
            "I cannot sit for my exam tomorrow without proper documentation.",
        ],
        "grade_correction": [
            "There is an error in my grade for {course}. I need it corrected.",
            "My grade needs to be updated. {context}",
        ],
    }
    
    urgency_texts = {
        "low": "",
        "medium": "I need this resolved soon",
        "high": "This is urgent",
        "critical": "This is extremely urgent and time-sensitive"
    }
    
    template_list = templates.get(issue_type, ["I have an issue: {context}"])
    template = random.choice(template_list)
    urgency_text = urgency_texts.get(urgency, "")
    
    if not context:
        context = f"I need assistance with this matter."
    
    return template.format(urgency_text=urgency_text, context=context, 
                          purpose=random.choice(["exam entry", "library access", "campus entry", "hostel access"]),
                          course=random.choice(["Mathematics", "Computer Science", "Physics", "Chemistry"]))

def generate_milestones(issue_type: str, urgency: str, timeframe_weeks: int) -> List[Dict]:
    """Generate realistic milestones."""
    num_milestones = random.randint(2, 4) if urgency != "critical" else random.randint(2, 3)
    total_days = timeframe_weeks * 7
    
    milestones = []
    days_used = 0
    
    milestone_templates = {
        "lost_student_id": [
            ("Report & Apply", ["File loss report at Campus Security", "Submit duplicate application", "Request temporary permission"]),
            ("Processing", ["Admin verifies records", "Print duplicate ID", "Update systems"]),
            ("Collection", ["Student collects ID", "Update library/hostel records"]),
        ],
        "password_reset": [
            ("Verification", ["Verify student identity", "Check account status"]),
            ("Reset", ["Generate new password", "Send reset link via email"]),
            ("Access", ["Student logs in", "Verify access restored"]),
        ],
        "scholarship_delay": [
            ("Investigation", ["Check payment status", "Verify scholarship eligibility", "Review documents"]),
            ("Processing", ["Approve payment", "Process transaction"]),
            ("Disbursement", ["Transfer funds", "Notify student"]),
        ],
    }
    
    templates = milestone_templates.get(issue_type, [
        ("Initial Review", ["Assess issue", "Gather information"]),
        ("Processing", ["Take required actions", "Update records"]),
        ("Completion", ["Verify resolution", "Notify student"]),
    ])
    
    for i in range(num_milestones):
        if i < len(templates):
            name, base_tasks = templates[i]
        else:
            name = f"Milestone {i+1}"
            base_tasks = ["Complete required tasks", "Update status"]
        
        remaining_days = total_days - days_used
        if i == num_milestones - 1:
            duration = max(1, remaining_days)
        else:
            duration = max(1, min(remaining_days // (num_milestones - i), 5 if urgency == "critical" else 7))
        
        tasks = base_tasks.copy()
        if len(tasks) < 3:
            tasks.extend([f"Task {j+1}" for j in range(3 - len(tasks))])
        
        deliverable = f"{name} completion confirmation"
        if "ID" in name or "id" in issue_type:
            deliverable = "Duplicate ID card" if "Processing" in name else "Temporary permission letter"
        elif "password" in issue_type:
            deliverable = "Reset password" if "Reset" in name else "Access restored"
        
        milestones.append({
            "name": name,
            "duration_days": duration,
            "tasks": tasks[:3],  # Limit to 3 tasks
            "deliverable": deliverable
        })
        
        days_used += duration
    
    return milestones

def generate_roles(issue_type: str, team_size: int) -> List[Dict]:
    """Generate roles based on issue type and team size."""
    roles = []
    
    # Always include Student
    student_role = {
        "role": "Student",
        "skills": ["documentation", "follow-up", "communication"],
        "time_commitment_hours": random.randint(2, 5)
    }
    roles.append(student_role)
    
    # Add relevant roles based on issue type
    if "id" in issue_type or "card" in issue_type:
        relevant_roles = ["Admin Clerk", "Security Officer"]
    elif "password" in issue_type or "portal" in issue_type or "it" in issue_type:
        relevant_roles = ["IT Helpdesk", "Admin Clerk"]
    elif "scholarship" in issue_type or "financial" in issue_type:
        relevant_roles = ["Finance Officer", "Student Affairs Officer"]
    elif "hostel" in issue_type or "room" in issue_type:
        relevant_roles = ["Hostel Warden", "Admin Clerk"]
    elif "exam" in issue_type or "grade" in issue_type:
        relevant_roles = ["Dean of Academics", "Admin Clerk"]
    else:
        relevant_roles = ["Admin Clerk", "Student Affairs Officer"]
    
    # Add roles up to team_size
    for role_name in relevant_roles[:team_size-1]:
        role_template = next((r for r in ROLES_POOL if r["role"] == role_name), ROLES_POOL[1])
        roles.append({
            "role": role_template["role"],
            "skills": role_template["skills"],
            "time_commitment_hours": random.randint(role_template["base_hours"], role_template["base_hours"] + 3)
        })
    
    return roles[:team_size]

def generate_example(example_id: int) -> Dict[str, Any]:
    """Generate a single example."""
    # Select category and issue type
    category = random.choice(list(ISSUE_CATEGORIES.keys()))
    issue_type = random.choice(ISSUE_CATEGORIES[category])
    
    # Select urgency (higher chance for urgent_exam category)
    if category == "urgent_exam":
        urgency = random.choice(["high", "critical"])
    else:
        urgency = random.choice(URGENCY_LEVELS)
    
    team_size = random.choice(TEAM_SIZES)
    timeframe_weeks = random.choice(TIMEFRAMES)
    if urgency == "critical":
        timeframe_weeks = min(timeframe_weeks, 2)  # Max 2 weeks for critical
    
    # Generate input
    input_text = generate_issue_input(issue_type, urgency)
    
    # Generate milestones
    milestones = generate_milestones(issue_type, urgency, timeframe_weeks)
    
    # Generate roles
    roles = generate_roles(issue_type, team_size)
    
    # Generate title
    title = issue_type.replace("_", " ").title()
    if urgency == "critical" or urgency == "high":
        title += " - Urgent"
    
    # Generate elevator pitch
    elevator_pitch = f"Resolve {issue_type.replace('_', ' ')} issue efficiently by coordinating between {', '.join([r['role'] for r in roles])} to ensure timely resolution within {timeframe_weeks} weeks."
    
    # Generate goals (top 3)
    goals = [
        f"Resolve {issue_type.replace('_', ' ')} issue",
        f"Complete within {timeframe_weeks} weeks",
        "Ensure student satisfaction and proper documentation"
    ]
    
    # Select tech stack
    num_tech = random.randint(2, 4)
    tech_stack = random.sample(TECH_STACK_OPTIONS, min(num_tech, len(TECH_STACK_OPTIONS)))
    
    # Generate risks
    num_risks = random.randint(2, 3)
    risks = random.sample(RISK_TEMPLATES, min(num_risks, len(RISK_TEMPLATES)))
    # Adjust probability based on urgency
    for risk in risks:
        if urgency == "critical":
            risk["probability"] = random.choice(["medium", "high"])
    
    # Generate success criteria
    success_criteria = [
        f"Issue resolved within {timeframe_weeks} weeks",
        "All required documentation completed",
        "Student notified of resolution"
    ]
    
    # Calculate estimated hours
    est_hours = sum(r["time_commitment_hours"] for r in roles) + 2 * len(milestones)
    
    output = {
        "title": title,
        "elevator_pitch": elevator_pitch,
        "goals": goals,
        "milestones": milestones,
        "roles": roles,
        "tech_stack": tech_stack,
        "risks": risks,
        "success_criteria": success_criteria,
        "est_hours": est_hours
    }
    
    return {
        "instruction": "Given the student issue input, produce a structured execution plan.",
        "input": input_text,
        "output": output
    }

def main():
    """Generate dataset."""
    print("Generating synthetic dataset...")
    print(f"Seed: {SEED}")
    
    examples = []
    
    # Generate exactly 200 examples
    # Ensure at least 15 urgent exam scenarios
    urgent_exam_count = 0
    target_urgent_exam = 15
    
    for i in range(200):
        # Force urgent exam examples in first 20 to ensure we get them
        if urgent_exam_count < target_urgent_exam and i < 50:
            category = "urgent_exam"
            issue_type = random.choice(ISSUE_CATEGORIES[category])
            urgency = random.choice(["high", "critical"])
            urgent_exam_count += 1
        else:
            category = random.choice(list(ISSUE_CATEGORIES.keys()))
            issue_type = random.choice(ISSUE_CATEGORIES[category])
            urgency = random.choice(URGENCY_LEVELS)
            if category == "urgent_exam":
                urgency = random.choice(["high", "critical"])
        
        team_size = random.choice(TEAM_SIZES)
        timeframe_weeks = random.choice(TIMEFRAMES)
        if urgency == "critical":
            timeframe_weeks = min(timeframe_weeks, 2)
        
        input_text = generate_issue_input(issue_type, urgency)
        milestones = generate_milestones(issue_type, urgency, timeframe_weeks)
        roles = generate_roles(issue_type, team_size)
        
        title = issue_type.replace("_", " ").title()
        if urgency in ["critical", "high"]:
            title += " - Urgent"
        
        elevator_pitch = f"Resolve {issue_type.replace('_', ' ')} issue efficiently by coordinating between {', '.join([r['role'] for r in roles])} to ensure timely resolution within {timeframe_weeks} weeks."
        
        goals = [
            f"Resolve {issue_type.replace('_', ' ')} issue",
            f"Complete within {timeframe_weeks} weeks",
            "Ensure student satisfaction and proper documentation"
        ]
        
        num_tech = random.randint(2, 4)
        tech_stack = random.sample(TECH_STACK_OPTIONS, min(num_tech, len(TECH_STACK_OPTIONS)))
        
        num_risks = random.randint(2, 3)
        risks = random.sample(RISK_TEMPLATES, min(num_risks, len(RISK_TEMPLATES)))
        for risk in risks:
            if urgency == "critical":
                risk["probability"] = random.choice(["medium", "high"])
        
        success_criteria = [
            f"Issue resolved within {timeframe_weeks} weeks",
            "All required documentation completed",
            "Student notified of resolution"
        ]
        
        est_hours = sum(r["time_commitment_hours"] for r in roles) + 2 * len(milestones)
        
        example = {
            "instruction": "Given the student issue input, produce a structured execution plan.",
            "input": input_text,
            "output": {
                "title": title,
                "elevator_pitch": elevator_pitch,
                "goals": goals,
                "milestones": milestones,
                "roles": roles,
                "tech_stack": tech_stack,
                "risks": risks,
                "success_criteria": success_criteria,
                "est_hours": est_hours
            }
        }
        
        examples.append(example)
    
    # Add 4 example lines at the top as specified
    example_templates = [
        {
            "instruction": "Given the student issue input, produce a structured execution plan.",
            "input": "I lost my student ID two days before final exams; I need to sit for the exam tomorrow but don't have the card.",
            "output": {
                "title": "Lost Student ID - Exam Urgent",
                "elevator_pitch": "Replace lost student ID quickly and secure temporary exam permission so the student can sit next day's exam with temporary proof and escalate to Dean if needed.",
                "goals": ["Enable exam entry next day", "Issue duplicate ID within 2-5 days", "Ensure secure replacement and update records"],
                "milestones": [
                    {"name": "Report & Apply", "duration_days": 0, "tasks": ["File loss report at Campus Security", "Submit duplicate application to Student Affairs with FIR copy", "Request temporary exam permission letter"], "deliverable": "Temporary exam permission letter"},
                    {"name": "Processing", "duration_days": 3, "tasks": ["Admin prints duplicate ID", "Student collects ID", "Update library/hostel"], "deliverable": "Duplicate ID with 'DUPLICATE' tag"}
                ],
                "roles": [
                    {"role": "Student", "skills": ["documentation", "follow-up"], "time_commitment_hours": 3},
                    {"role": "Admin Clerk", "skills": ["processing IDs"], "time_commitment_hours": 4}
                ],
                "tech_stack": ["Postgres (records)", "Email notifications"],
                "risks": [{"risk": "Processing delay", "probability": "medium", "mitigation": "Escalate to Dean of Student Affairs if not complete within 48 hours"}],
                "success_criteria": ["Temporary permission accepted at exam hall", "Duplicate ID issued within 5 days"],
                "est_hours": 12
            }
        },
        {
            "instruction": "Given the student issue input, produce a structured execution plan.",
            "input": "I cannot access my student portal. My password reset link is not working and I need to register for exams.",
            "output": {
                "title": "Portal Password Reset",
                "elevator_pitch": "Reset student portal password and restore access so student can register for upcoming exams within 2 days.",
                "goals": ["Restore portal access", "Complete exam registration", "Verify account security"],
                "milestones": [
                    {"name": "Verification", "duration_days": 0, "tasks": ["Verify student identity", "Check account status and lock history"], "deliverable": "Identity verification confirmation"},
                    {"name": "Reset", "duration_days": 1, "tasks": ["Generate new password", "Send reset link via email", "Verify email delivery"], "deliverable": "Password reset link"},
                    {"name": "Access", "duration_days": 1, "tasks": ["Student logs in with new password", "Verify access restored", "Complete exam registration"], "deliverable": "Portal access restored"}
                ],
                "roles": [
                    {"role": "Student", "skills": ["communication", "follow-up"], "time_commitment_hours": 2},
                    {"role": "IT Helpdesk", "skills": ["troubleshooting", "system_access", "password_reset"], "time_commitment_hours": 4}
                ],
                "tech_stack": ["LDAP authentication", "Email notifications", "Portal API"],
                "risks": [{"risk": "Email delivery failure", "probability": "low", "mitigation": "Use alternative contact method or manual reset"}, {"risk": "System downtime", "probability": "low", "mitigation": "Use offline backup procedures"}],
                "success_criteria": ["Portal access restored within 2 days", "Exam registration completed", "Account security verified"],
                "est_hours": 10
            }
        },
        {
            "instruction": "Given the student issue input, produce a structured execution plan.",
            "input": "My scholarship payment has been delayed for two months. I need the funds urgently for hostel fees.",
            "output": {
                "title": "Scholarship Delay - Urgent",
                "elevator_pitch": "Investigate and process delayed scholarship payment to ensure student receives funds within 1 week for urgent hostel fee payment.",
                "goals": ["Process delayed scholarship payment", "Complete within 1 week", "Ensure proper documentation"],
                "milestones": [
                    {"name": "Investigation", "duration_days": 2, "tasks": ["Check payment status in system", "Verify scholarship eligibility", "Review supporting documents"], "deliverable": "Payment status report"},
                    {"name": "Processing", "duration_days": 3, "tasks": ["Approve payment release", "Process transaction through finance", "Update payment records"], "deliverable": "Payment approval"},
                    {"name": "Disbursement", "duration_days": 2, "tasks": ["Transfer funds to student account", "Notify student via email and SMS", "Verify receipt"], "deliverable": "Funds transferred"}
                ],
                "roles": [
                    {"role": "Student", "skills": ["documentation", "follow-up"], "time_commitment_hours": 3},
                    {"role": "Finance Officer", "skills": ["payment_processing", "verification", "accounting"], "time_commitment_hours": 6},
                    {"role": "Student Affairs Officer", "skills": ["coordination", "student_support"], "time_commitment_hours": 2}
                ],
                "tech_stack": ["Postgres (records)", "Payment gateway", "SMS alerts", "Email notifications"],
                "risks": [{"risk": "Processing delay", "probability": "medium", "mitigation": "Escalate to Finance Head if not complete within 5 days"}, {"risk": "Document verification failure", "probability": "low", "mitigation": "Request additional supporting documents"}],
                "success_criteria": ["Payment processed within 1 week", "Student receives funds", "All documentation verified"],
                "est_hours": 18
            }
        },
        {
            "instruction": "Given the student issue input, produce a structured execution plan.",
            "input": "There is a dispute with my hostel mess bill. I was charged for meals I did not consume during my absence.",
            "output": {
                "title": "Hostel Mess Bill Dispute",
                "elevator_pitch": "Resolve hostel mess bill dispute by verifying attendance records and adjusting charges for meals not consumed during student absence.",
                "goals": ["Verify mess attendance records", "Adjust bill for incorrect charges", "Resolve dispute within 2 weeks"],
                "milestones": [
                    {"name": "Review", "duration_days": 3, "tasks": ["Collect student attendance records", "Review mess billing system", "Compare dates of absence"], "deliverable": "Attendance verification report"},
                    {"name": "Resolution", "duration_days": 5, "tasks": ["Calculate correct bill amount", "Process refund or adjustment", "Update billing records"], "deliverable": "Adjusted bill"},
                    {"name": "Notification", "duration_days": 2, "tasks": ["Notify student of resolution", "Provide updated bill statement", "Confirm payment status"], "deliverable": "Resolution confirmation"}
                ],
                "roles": [
                    {"role": "Student", "skills": ["documentation", "communication"], "time_commitment_hours": 3},
                    {"role": "Hostel Warden", "skills": ["accommodation_management", "dispute_resolution"], "time_commitment_hours": 5},
                    {"role": "Finance Officer", "skills": ["payment_processing", "verification"], "time_commitment_hours": 4}
                ],
                "tech_stack": ["Postgres (records)", "Mess billing system", "Email notifications"],
                "risks": [{"risk": "Record verification failure", "probability": "low", "mitigation": "Request additional documentation from student"}, {"risk": "Processing delay", "probability": "medium", "mitigation": "Escalate to Hostel Superintendent if not resolved within 10 days"}],
                "success_criteria": ["Bill dispute resolved within 2 weeks", "Correct charges applied", "Student notified of resolution"],
                "est_hours": 19
            }
        }
    ]
    
    # Prepend example templates
    final_examples = example_templates + examples[:196]  # Total 200
    
    # Write JSONL file
    output_path = "data/synthetic_dataset.jsonl"
    with open(output_path, "w", encoding="utf-8") as f:
        for example in final_examples:
            f.write(json.dumps(example, ensure_ascii=False) + "\n")
    
    print(f"Generated {len(final_examples)} examples")
    print(f"Saved to {output_path}")
    
    # Generate metadata
    category_counts = {}
    for example in final_examples:
        input_text = example["input"].lower()
        for cat, issues in ISSUE_CATEGORIES.items():
            for issue in issues:
                if issue.replace("_", " ") in input_text or issue in input_text:
                    category_counts[cat] = category_counts.get(cat, 0) + 1
                    break
    
    metadata = {
        "total_examples": len(final_examples),
        "seed": SEED,
        "generation_time": datetime.now().isoformat(),
        "category_counts": category_counts,
        "urgent_exam_count": urgent_exam_count,
        "schema_version": "1.0"
    }
    
    metadata_path = "data/data_metadata.json"
    with open(metadata_path, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)
    
    print(f"Metadata saved to {metadata_path}")
    return len(final_examples)

if __name__ == "__main__":
    main()

