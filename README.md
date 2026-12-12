# AIOps: GenAI Log Analyzer

## 🎯 Objective
Reduce Mean Time to Recovery (MTTR) by using Generative AI to automatically analyze application logs and generate Root Cause Analysis (RCA) reports.

## 🏗️ Architecture
1. Python script queries the **Grafana Loki API** for recent application logs.
2. Filters out noise (e.g., successful `/metrics` scraping from Prometheus).
3. Formats the error logs into a structured prompt.
4. Sends the prompt to the **Google Gemini API** (`gemini-3.5-flash-lite`).
5. The AI returns a structured RCA and a 3-step Remediation Plan.

## 🧠 Why this matters (Interview Perspective)
Traditional alerting tells you *that* a system is down (e.g., "HTTP 500 errors detected"). This AIOps tool tells you *why* it is down and *how* to fix it, bridging the gap between observability and incident response.

## 🚀 Proof of Concept (AI Output)
*During testing, the AI successfully analyzed Flask production logs and identified that the application was running on a non-production WSGI server (the Flask dev server). It recommended migrating to Gunicorn, adding Kubernetes Liveness/Readiness probes, and setting CPU/Memory limits.*

## 🛠️ How to Run
1. `kubectl port-forward service/loki 3100:3100`
2. `python3 analyzer.py`
