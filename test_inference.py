import requests
import json
import time

msg = [
    "Lost ID", 
    "Low attendance", 
    "Hostel complaint", 
    "Spectacles lost", 
    "Harassment complaint"
]

url = "http://127.0.0.1:8000/generate"


print(f"Testing {len(msg)} cases against {url}...\n")

with open("verification_report.txt", "w", encoding="utf-8") as f:
    f.write(f"Testing {len(msg)} cases against {url}...\n\n")

    for i, m in enumerate(msg):
        f.write(f"--- Case {i+1}: {m} ---\n")
        payload = {
            "title": m,
            "description": f"I am facing an issue regarding {m.lower()}. Please help.",
            "constraints": "Urgent"
        }
        
        try:
            start = time.time()
            response = requests.post(url, json=payload)
            duration = time.time() - start
            
            if response.status_code == 200:
                data = response.json()
                answer = data.get("answer", "")
                metadata = data.get("metadata", {})
                model_used = metadata.get("model_used", "unknown")
                
                f.write(f"Status: {response.status_code} (Time: {duration:.2f}s)\n")
                f.write(f"Model Used: {model_used}\n")
                f.write(f"Response Length: {len(answer)}\n")
                f.write("Response Preview:\n")
                f.write(f"{answer}\n")
                
                if model_used == "fallback":
                    f.write("[WARNING] FALLBACK USED\n")
                elif answer == "Model could not generate response":
                    f.write("[FAILURE] Model returned error message\n")
                else:
                    f.write("[SUCCESS] Model generated content\n")
            else:
                f.write(f"[ERROR] {response.status_code} - {response.text}\n")
                
        except Exception as e:
            f.write(f"[EXCEPTION] {e}\n")
        
        f.write("\n")
print("Verification complete. Check verification_report.txt")

