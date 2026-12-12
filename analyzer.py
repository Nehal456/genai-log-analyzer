import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
LOKI_URL = "http://localhost:3100/loki/api/v1/query_range"

def get_error_logs():
    # Query Loki for the last 10 lines of logs from our Flask app
    params = {
        "query": '{app="devops-app"} != "/metrics"',
        "limit": "10",
        "direction": "backward"
    }
    print("🔍 Fetching logs from Loki...")
    response = requests.get(LOKI_URL, params=params)
    
    if response.status_code != 200:
        print(f"❌ Failed to fetch logs: {response.text}")
        return None
        
    data = response.json()
    logs = []
    try:
        for stream in data["data"]["result"]:
            for entry in stream["values"]:
                logs.append(entry[1]) # The log message is the second item
    except KeyError:
        print("No logs found in Loki.")
        return None
        
    return "\n".join(logs)

def analyze_with_genai(logs):
    print("🧠 Sending logs to Gemini for RCA...")
    # UPDATED: Use a current model like gemini-3.5-flash-lite or gemini-flash-latest
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key={API_KEY}"
    headers = {'Content-Type': 'application/json'}
    
    prompt = f"""
    You are a Senior Site Reliability Engineer (SRE). 
    Analyze the following application logs and provide:
    1. A brief Root Cause Analysis (RCA).
    2. A 3-step Remediation Plan.
    
    Logs:
    {logs}
    """
    
    payload = {
        "contents": [{
            "parts": [{"text": prompt}]
        }]
    }
    
    response = requests.post(url, headers=headers, data=json.dumps(payload))
    
    if response.status_code == 200:
        result = response.json()
        ai_text = result['candidates'][0]['content']['parts'][0]['text']
        print("\n" + "="*50)
        print("🤖 AI ROOT CAUSE ANALYSIS")
        print("="*50)
        print(ai_text)
        print("="*50)
    else:
        print(f"❌ GenAI API Error: {response.text}")

if __name__ == "__main__":
    logs = get_error_logs()
    if logs:
        print(f"\n✅ Retrieved {len(logs.splitlines())} log lines.")
        analyze_with_genai(logs)
