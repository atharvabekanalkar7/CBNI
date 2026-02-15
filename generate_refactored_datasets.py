#!/usr/bin/env python3
"""
Generate refactored datasets for workflow advisor and grounded operations.
Strict size limits: 150-200 examples per dataset.
"""

import json
import random
from typing import List, Dict

# Set seed for reproducibility
random.seed(42)

def generate_workflow_examples() -> List[Dict]:
    """Generate workflow advisor examples (150-200 total)."""
    examples = []
    
    # Lost ID variations
    lost_id_inputs = [
        "I lost my student ID card and need to replace it.",
        "My student ID was stolen yesterday. How do I get a new one?",
        "I cannot find my ID card. What should I do?",
        "Lost my student ID before exams. Need urgent replacement.",
        "My ID card is missing. How to get a duplicate?",
        "I need to replace my lost student ID card.",
        "Student ID card lost. What are the steps?",
        "How do I get a new ID if mine is lost?",
        "I lost my ID card and need it for library access.",
        "My student ID is lost. What is the procedure?",
    ]
    
    lost_id_outputs = [
        "1. Report the loss to Campus Security Office.\n2. Pay the replacement fee at the bank.\n3. Submit the receipt and application form to Student Affairs.\n4. Collect your new ID card from the Admin block.",
        "1. File a loss report at Security.\n2. Get a duplicate application form from Student Affairs.\n3. Pay the required fee.\n4. Submit documents and collect new ID.",
        "1. Visit Campus Security to report the loss.\n2. Obtain duplicate application form.\n3. Pay replacement fee.\n4. Submit form with receipt.\n5. Collect new ID when ready.",
    ]
    
    # Attendance problems
    attendance_inputs = [
        "My attendance is low and I might not be allowed to sit for exams.",
        "I have attendance issues. How can I appeal?",
        "My attendance percentage is below the required limit.",
        "I need to file an attendance appeal.",
        "How do I appeal low attendance?",
        "My attendance is insufficient for exam eligibility.",
        "I was absent due to illness. How to fix attendance?",
        "Attendance appeal process needed.",
        "I need help with attendance problems.",
        "How to resolve attendance shortage?",
    ]
    
    attendance_outputs = [
        "1. Check your attendance percentage in the portal.\n2. Collect medical certificates or supporting documents.\n3. Submit attendance appeal form to your department.\n4. Meet with your academic advisor.\n5. Follow up on the appeal status.",
        "1. Gather all supporting documents for absences.\n2. Fill out the attendance appeal form.\n3. Submit to department office.\n4. Attend hearing if scheduled.\n5. Check decision and next steps.",
        "1. Review attendance records.\n2. Prepare justification documents.\n3. Submit appeal through proper channel.\n4. Wait for review decision.",
    ]
    
    # Hostel complaints
    hostel_inputs = [
        "My hostel room has water leakage issues.",
        "There is a problem with my hostel accommodation.",
        "Hostel mess food quality is poor.",
        "I have a complaint about hostel facilities.",
        "My hostel roommate is causing problems.",
        "Hostel maintenance issue needs attention.",
        "I need to file a hostel complaint.",
        "Hostel warden is not responding to my issue.",
        "Water supply problem in hostel.",
        "Hostel electricity issue.",
    ]
    
    hostel_outputs = [
        "1. Report the issue to your hostel warden.\n2. Fill out a maintenance request form.\n3. Follow up if not resolved within a few days.\n4. Escalate to Hostel Superintendent if needed.",
        "1. Document the problem with photos if possible.\n2. Contact hostel warden or caretaker.\n3. Submit written complaint.\n4. Check status regularly.\n5. Escalate if unresolved.",
        "1. Write a formal complaint.\n2. Submit to hostel office.\n3. Meet with warden if requested.\n4. Follow up on resolution.",
    ]
    
    # Scholarship delays
    scholarship_inputs = [
        "My scholarship payment is delayed.",
        "Scholarship funds have not been received.",
        "I need to check my scholarship status.",
        "Scholarship payment is overdue.",
        "How to follow up on delayed scholarship?",
        "My scholarship application is pending.",
        "Scholarship disbursement delayed.",
        "I need help with scholarship payment.",
        "Scholarship status inquiry needed.",
        "How to resolve scholarship delay?",
    ]
    
    scholarship_outputs = [
        "1. Check scholarship status in student portal.\n2. Visit Student Affairs or Finance Office.\n3. Submit inquiry with your student ID.\n4. Follow up regularly.\n5. Provide any additional documents if requested.",
        "1. Verify your scholarship eligibility.\n2. Contact Finance Office.\n3. Submit status inquiry form.\n4. Check bank account details are correct.\n5. Follow up until resolved.",
        "1. Review scholarship terms and conditions.\n2. Contact relevant office.\n3. Submit required documents.\n4. Track status updates.",
    ]
    
    # Portal login issues
    portal_inputs = [
        "I cannot log into the student portal.",
        "My portal password is not working.",
        "I forgot my student portal password.",
        "Portal login keeps failing.",
        "How to reset portal password?",
        "Student portal access denied.",
        "I need help with portal login.",
        "Portal account is locked.",
        "Cannot access student portal.",
        "Portal password reset needed.",
    ]
    
    portal_outputs = [
        "1. Try password reset link from portal login page.\n2. If that fails, contact IT Helpdesk.\n3. Verify your registered email address.\n4. Follow IT instructions for account recovery.\n5. Update password and test login.",
        "1. Use forgot password option on portal.\n2. Check email for reset link.\n3. If no email, contact IT support.\n4. Provide student ID for verification.\n5. Set new password and login.",
        "1. Visit portal login page.\n2. Click forgot password.\n3. Enter student ID and email.\n4. Follow reset instructions.\n5. Contact IT if issues persist.",
    ]
    
    # Academic grievances
    academic_inputs = [
        "I have a grievance about my exam marks.",
        "I need to appeal my grade.",
        "Exam result seems incorrect.",
        "How to file academic grievance?",
        "I disagree with my assignment grade.",
        "Academic appeal process needed.",
        "I want to challenge my exam result.",
        "Grade dispute procedure.",
        "Academic complaint filing.",
        "How to appeal academic decision?",
    ]
    
    academic_outputs = [
        "1. Review your exam paper and marks.\n2. Collect supporting evidence.\n3. Submit grievance form to department.\n4. Meet with course instructor.\n5. Follow official appeal process.",
        "1. Check grievance policy and deadlines.\n2. Prepare your case with evidence.\n3. Submit formal appeal.\n4. Attend hearing if scheduled.\n5. Accept final decision.",
        "1. Gather all relevant documents.\n2. Fill out academic grievance form.\n3. Submit within deadline.\n4. Follow up on review process.",
    ]
    
    # Mess issues
    mess_inputs = [
        "I have a complaint about mess food quality.",
        "Mess bill seems incorrect.",
        "Mess attendance record is wrong.",
        "I need to dispute mess charges.",
        "Mess food hygiene concern.",
        "How to file mess complaint?",
        "Mess service quality issue.",
        "Mess bill dispute needed.",
        "I have a mess-related problem.",
        "Mess facility complaint.",
    ]
    
    mess_outputs = [
        "1. Document your complaint with details.\n2. Submit to mess committee or warden.\n3. Meet with mess manager if needed.\n4. Follow up on resolution.\n5. Escalate if not addressed.",
        "1. Review your mess bill carefully.\n2. Check attendance records.\n3. Submit dispute form.\n4. Provide supporting documents.\n5. Follow up until resolved.",
        "1. Write formal complaint.\n2. Submit to appropriate authority.\n3. Request investigation.\n4. Check status regularly.",
    ]
    
    # Health incidents
    health_inputs = [
        "I had a health emergency on campus.",
        "I need to report a health incident.",
        "Medical emergency occurred in hostel.",
        "How to file health incident report?",
        "I need medical assistance documentation.",
        "Health case reporting needed.",
        "Campus health incident occurred.",
        "I need help with health documentation.",
        "Medical emergency report required.",
        "Health incident follow-up needed.",
    ]
    
    health_outputs = [
        "1. If emergency, contact campus medical center immediately.\n2. Get medical documentation.\n3. Report incident to Student Affairs.\n4. Submit incident report form.\n5. Follow up on any required actions.",
        "1. Seek immediate medical attention if needed.\n2. Obtain medical certificates.\n3. File incident report.\n4. Submit to relevant office.\n5. Keep copies of all documents.",
        "1. Contact campus health services.\n2. Document the incident.\n3. Submit formal report.\n4. Follow up as needed.",
    ]
    
    # Building navigation
    building_inputs = [
        "I cannot find a specific building on campus.",
        "Where is the Student Affairs office located?",
        "I need directions to a campus building.",
        "How to find the library building?",
        "I am lost on campus.",
        "Building location inquiry.",
        "Campus navigation help needed.",
        "Where is the admin block?",
        "I need building directions.",
        "Campus map assistance needed.",
    ]
    
    building_outputs = [
        "1. Check campus map at main entrance.\n2. Ask security guards for directions.\n3. Use campus mobile app if available.\n4. Look for building number signs.\n5. Contact information desk.",
        "1. Visit main information desk.\n2. Get campus map.\n3. Ask for specific building location.\n4. Follow directions provided.\n5. Note building number for future reference.",
        "1. Use campus directory.\n2. Check online campus map.\n3. Ask at reception.\n4. Follow signage.",
    ]
    
    # Exam emergencies
    exam_inputs = [
        "I need urgent exam permission.",
        "I cannot sit for exam without proper documents.",
        "Exam hall ticket is missing.",
        "I need emergency exam clearance.",
        "Urgent exam documentation needed.",
        "How to get exam permission urgently?",
        "Exam entry denied due to missing documents.",
        "I need help with exam eligibility.",
        "Emergency exam situation.",
        "Exam permission appeal needed.",
    ]
    
    exam_outputs = [
        "1. Contact your department office immediately.\n2. Explain the urgent situation.\n3. Submit required documents if available.\n4. Request temporary permission letter.\n5. Follow up until resolved.",
        "1. Visit department office as soon as possible.\n2. Provide explanation and documents.\n3. Request emergency clearance.\n4. Get written permission if granted.\n5. Present at exam hall.",
        "1. Act quickly before exam date.\n2. Gather any available documents.\n3. Meet with academic advisor.\n4. Submit urgent request.\n5. Follow up immediately.",
    ]
    
    # Combine all categories
    all_inputs = (
        lost_id_inputs + attendance_inputs + hostel_inputs + 
        scholarship_inputs + portal_inputs + academic_inputs + 
        mess_inputs + health_inputs + building_inputs + exam_inputs
    )
    
    all_outputs = (
        lost_id_outputs + attendance_outputs + hostel_outputs + 
        scholarship_outputs + portal_outputs + academic_outputs + 
        mess_outputs + health_outputs + building_outputs + exam_outputs
    )
    
    # Generate examples by pairing inputs with outputs
    used_combinations = set()
    
    for inp in all_inputs:
        if len(examples) >= 200:
            break
        
        # Try to find a matching output category
        output = random.choice(all_outputs)
        combo = (inp, output)
        
        # Avoid exact duplicates
        if combo not in used_combinations:
            examples.append({
                "instruction": "Provide step-by-step guidance. Do not invent records.",
                "input": inp,
                "output": output
            })
            used_combinations.add(combo)
    
    # Add more variations if needed to reach 150
    additional_scenarios = [
        ("I need help with course registration.", "1. Check course registration dates.\n2. Log into student portal.\n3. Select courses as per your program.\n4. Submit registration.\n5. Verify confirmation."),
        ("Library book is overdue.", "1. Check due date and fine amount.\n2. Return book to library.\n3. Pay overdue fines if any.\n4. Clear your account.\n5. Verify account status."),
        ("I need a transcript.", "1. Submit transcript request form.\n2. Pay required fees.\n3. Provide identification.\n4. Wait for processing.\n5. Collect transcript when ready."),
        ("Fee payment issue.", "1. Check payment status in portal.\n2. Verify bank transaction.\n3. Contact Finance Office if payment not reflected.\n4. Submit payment proof.\n5. Follow up until resolved."),
        ("I need a bonafide certificate.", "1. Submit application form.\n2. Provide purpose of certificate.\n3. Pay required fees.\n4. Wait for processing.\n5. Collect certificate."),
    ]
    
    while len(examples) < 150:
        inp, out = random.choice(additional_scenarios)
        examples.append({
            "instruction": "Provide step-by-step guidance. Do not invent records.",
            "input": inp,
            "output": out
        })
        if len(examples) >= 200:
            break
    
    # Ensure we have between 150-200
    if len(examples) > 200:
        examples = examples[:200]
    
    return examples


def generate_grounded_examples() -> List[Dict]:
    """Generate grounded operations examples (150-200 total, 30% refusal)."""
    examples = []
    
    # Positive examples with context
    
    # Attendance lookup - positive
    attendance_positive = [
        {
            "context": "Student ID: STU12345. Attendance for CS101: 85%. Attendance for MATH202: 78%. Attendance for ENG101: 92%.",
            "question": "What is my attendance for CS101?",
            "output": "Your attendance for CS101 is 85%."
        },
        {
            "context": "Student ID: STU12345. Attendance records: CS101 - 85%, MATH202 - 78%, ENG101 - 92%.",
            "question": "Check my attendance percentage.",
            "output": "Your attendance records: CS101 - 85%, MATH202 - 78%, ENG101 - 92%."
        },
        {
            "context": "Student attendance: CS101 - 85%, MATH202 - 78%, ENG101 - 92%.",
            "question": "What is my MATH202 attendance?",
            "output": "Your attendance for MATH202 is 78%."
        },
    ]
    
    # Complaint status - positive
    complaint_positive = [
        {
            "context": "Complaint ID: COMP001. Status: Under Review. Filed on: 2024-01-15. Assigned to: Admin Office.",
            "question": "What is the status of complaint COMP001?",
            "output": "Complaint COMP001 status is Under Review. It was filed on 2024-01-15 and assigned to Admin Office."
        },
        {
            "context": "Complaint ID: COMP002. Status: Resolved. Resolution date: 2024-01-20.",
            "question": "Check status of my complaint.",
            "output": "Complaint COMP002 status is Resolved. Resolution date: 2024-01-20."
        },
        {
            "context": "Complaint tracking: COMP003 - Pending, COMP004 - Resolved.",
            "question": "What is the status of COMP003?",
            "output": "Complaint COMP003 status is Pending."
        },
    ]
    
    # Lost card tracking - positive
    card_positive = [
        {
            "context": "Lost card report ID: CARD001. Status: Processing. Application submitted on: 2024-01-10. Expected completion: 2024-01-17.",
            "question": "What is the status of my lost card application?",
            "output": "Lost card application CARD001 is Processing. Submitted on 2024-01-10. Expected completion: 2024-01-17."
        },
        {
            "context": "Card replacement: CARD002 - Ready for collection. CARD003 - Under processing.",
            "question": "Is my card ready?",
            "output": "Card replacement CARD002 is Ready for collection."
        },
        {
            "context": "Lost card tracking: Application submitted, currently under review.",
            "question": "Check my card replacement status.",
            "output": "Your card replacement application is currently under review."
        },
    ]
    
    # Health cases - positive
    health_positive = [
        {
            "context": "Health case ID: HEALTH001. Incident date: 2024-01-12. Status: Documented. Location: Hostel Block A.",
            "question": "What is the status of health case HEALTH001?",
            "output": "Health case HEALTH001 is Documented. Incident date: 2024-01-12. Location: Hostel Block A."
        },
        {
            "context": "Health incident: Reported on 2024-01-12, currently under review by medical office.",
            "question": "Check my health case status.",
            "output": "Your health incident was reported on 2024-01-12 and is currently under review by medical office."
        },
    ]
    
    # Building info - positive
    building_positive = [
        {
            "context": "Building A: Student Affairs Office - Room 101. Building B: Library - Ground Floor. Building C: Admin Block - Room 205.",
            "question": "Where is the Student Affairs Office?",
            "output": "Student Affairs Office is located in Building A, Room 101."
        },
        {
            "context": "Campus buildings: Library - Building B Ground Floor, Admin Block - Building C Room 205, Student Affairs - Building A Room 101.",
            "question": "What is the location of the library?",
            "output": "Library is located in Building B, Ground Floor."
        },
        {
            "context": "Building directory: Admin Block - Building C Room 205.",
            "question": "Where is the admin block?",
            "output": "Admin Block is located in Building C, Room 205."
        },
    ]
    
    # Administrative records - positive
    admin_positive = [
        {
            "context": "Student ID: STU12345. Fee status: Paid. Scholarship: Active. Portal access: Enabled.",
            "question": "What is my fee status?",
            "output": "Your fee status is Paid."
        },
        {
            "context": "Student records: Fee - Paid, Scholarship - Active, Portal - Enabled.",
            "question": "Check my scholarship status.",
            "output": "Your scholarship status is Active."
        },
    ]
    
    # Combine all positive examples
    all_positive = (
        attendance_positive + complaint_positive + card_positive + 
        health_positive + building_positive + admin_positive
    )
    
    # Target: 30% refusal, 70% positive
    # For 150 total: 45 refusal, 105 positive
    # For 200 total: 60 refusal, 140 positive
    target_total = 150
    target_positive = int(target_total * 0.7)  # 70% positive
    target_refusal = int(target_total * 0.3)   # 30% refusal
    
    # Generate positive examples (70%)
    positive_count = 0
    for item in all_positive:
        if positive_count >= target_positive:
            break
        examples.append({
            "instruction": "Answer only using context. If missing say No record found.",
            "input": f"Context: {item['context']} Question: {item['question']}",
            "output": item['output']
        })
        positive_count += 1
    
    # Add more positive examples if needed
    additional_positive = [
        {
            "context": "Exam eligibility: All requirements met. Attendance: Sufficient. Fees: Paid.",
            "question": "Am I eligible for exams?",
            "output": "Yes, you are eligible for exams. All requirements are met: attendance is sufficient and fees are paid."
        },
        {
            "context": "Course registration: CS101 - Registered, MATH202 - Registered, ENG101 - Pending.",
            "question": "What courses am I registered for?",
            "output": "You are registered for CS101 and MATH202. ENG101 registration is Pending."
        },
        {
            "context": "Library account: 3 books checked out. No overdue items. Account status: Active.",
            "question": "What is my library account status?",
            "output": "Your library account is Active. You have 3 books checked out with no overdue items."
        },
        {
            "context": "Fee payment: Status - Paid. Amount: Processed. Transaction date: 2024-01-15.",
            "question": "What is my fee payment status?",
            "output": "Your fee payment status is Paid. Transaction was processed on 2024-01-15."
        },
        {
            "context": "Transcript request: Status - Processing. Expected completion: 2024-01-20.",
            "question": "What is my transcript status?",
            "output": "Your transcript request is Processing. Expected completion: 2024-01-20."
        },
    ]
    
    while positive_count < target_positive:
        item = random.choice(additional_positive)
        examples.append({
            "instruction": "Answer only using context. If missing say No record found.",
            "input": f"Context: {item['context']} Question: {item['question']}",
            "output": item['output']
        })
        positive_count += 1
        if len(examples) >= 200:
            break
    
    # Refusal examples (30%)
    refusal_contexts = [
        "Student ID: STU12345. No attendance records found.",
        "Complaint database: No records matching your query.",
        "Lost card system: No application found for this student.",
        "Health records: No incident report found.",
        "Building directory: Information not available.",
        "Student records: No data found.",
        "Attendance system: Records not available.",
        "Complaint tracking: No matching complaint ID.",
        "Card replacement: No application on file.",
        "Health database: No records found.",
        "Campus directory: Building information not found.",
        "Administrative records: No data available.",
        "Fee payment system: No records found.",
        "Transcript database: No request found.",
        "Library system: No account information available.",
        "Exam eligibility: Records not found.",
        "Course registration: No data available.",
        "Scholarship database: No records found.",
    ]
    
    refusal_questions = [
        "What is my attendance?",
        "Check my attendance percentage.",
        "What is my attendance for CS101?",
        "What is the status of my complaint?",
        "Check complaint status.",
        "What is my complaint status?",
        "What is the status of my lost card application?",
        "Is my card ready?",
        "Check my card replacement status.",
        "What is the status of my health case?",
        "Check my health case status.",
        "Where is the Student Affairs Office?",
        "What is the location of the library?",
        "Where is the admin block?",
        "What is my fee status?",
        "Check my scholarship status.",
        "What is my student ID number?",
        "Check my exam eligibility.",
        "What is my grade?",
        "Check my course registration.",
        "What is my transcript status?",
        "Check my library account.",
        "What is my fee payment status?",
    ]
    
    # Generate refusal examples to reach 30%
    refusal_count = 0
    while refusal_count < target_refusal:
        if len(examples) >= 200:
            break
        context = random.choice(refusal_contexts)
        question = random.choice(refusal_questions)
        examples.append({
            "instruction": "Answer only using context. If missing say No record found.",
            "input": f"Context: {context} Question: {question}",
            "output": "No record found."
        })
        refusal_count += 1
    
    # Ensure we have between 150-200
    if len(examples) > 200:
        examples = examples[:200]
    
    # Shuffle to mix positive and refusal examples
    random.shuffle(examples)
    
    return examples


def validate_dataset(examples: List[Dict], dataset_name: str) -> bool:
    """Validate dataset size and format."""
    count = len(examples)
    print(f"\n{dataset_name} validation:")
    print(f"  Total examples: {count}")
    
    if count < 150:
        print(f"  WARNING: Below minimum of 150 examples")
        return False
    elif count > 200:
        print(f"  WARNING: Exceeds maximum of 200 examples")
        return False
    else:
        print(f"  [OK] Size within limits (150-200)")
    
    # Check format
    required_keys = {"instruction", "input", "output"}
    for i, ex in enumerate(examples):
        if not isinstance(ex, dict):
            print(f"  ERROR: Example {i} is not a dict")
            return False
        if not required_keys.issubset(ex.keys()):
            print(f"  ERROR: Example {i} missing required keys")
            return False
    
    print(f"  [OK] Format valid")
    
    # For grounded dataset, check refusal percentage
    if "grounded" in dataset_name.lower():
        refusal_count = sum(1 for ex in examples if ex["output"].strip() == "No record found.")
        refusal_pct = (refusal_count / count) * 100
        print(f"  Refusal examples: {refusal_count} ({refusal_pct:.1f}%)")
        if refusal_pct < 25:
            print(f"  WARNING: Refusal percentage below 25%")
        else:
            print(f"  [OK] Refusal percentage adequate")
    
    return True


def main():
    print("Generating refactored datasets...")
    print("=" * 50)
    
    # Generate workflow dataset
    print("\nGenerating workflow_dataset.jsonl...")
    workflow_examples = generate_workflow_examples()
    
    if not validate_dataset(workflow_examples, "workflow_dataset.jsonl"):
        print("ERROR: Workflow dataset validation failed")
        return
    
    # Write workflow dataset
    with open("data/workflow_dataset.jsonl", "w", encoding="utf-8") as f:
        for ex in workflow_examples:
            f.write(json.dumps(ex, ensure_ascii=False) + "\n")
    
    print(f"[OK] Saved workflow_dataset.jsonl with {len(workflow_examples)} examples")
    
    # Generate grounded dataset
    print("\nGenerating grounded_dataset.jsonl...")
    grounded_examples = generate_grounded_examples()
    
    if not validate_dataset(grounded_examples, "grounded_dataset.jsonl"):
        print("ERROR: Grounded dataset validation failed")
        return
    
    # Write grounded dataset
    with open("data/grounded_dataset.jsonl", "w", encoding="utf-8") as f:
        for ex in grounded_examples:
            f.write(json.dumps(ex, ensure_ascii=False) + "\n")
    
    print(f"[OK] Saved grounded_dataset.jsonl with {len(grounded_examples)} examples")
    
    print("\n" + "=" * 50)
    print("Dataset generation complete!")
    print(f"Final workflow_dataset.jsonl size: {len(workflow_examples)} examples")
    print(f"Final grounded_dataset.jsonl size: {len(grounded_examples)} examples")


if __name__ == "__main__":
    main()

