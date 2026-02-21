# Forensic Assistant Chatbot

A clean Flask + OpenAI chatbot interface for cybersecurity and digital forensics support.

## Features
- Formal web UI (HTML/CSS/JS)
- Forensic-focused assistant prompt
- API endpoint for chat requests
- Supports these domains:
  - Digital Evidence Collection
  - Chain of Custody
  - Email Forensics
  - Disk Imaging
  - Malware Analysis
  - Log Analysis
  - Legal Procedures in Cybercrime

## Setup
1. Create a Python virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set environment variables:
   ```bash
   export OPENAI_API_KEY="your_api_key"
   export OPENAI_MODEL="gpt-4o-mini"   # optional
   ```
4. Run:
   ```bash
   python app.py
   ```
5. Open `http://localhost:5000`.

## API
`POST /api/chat`

Request:
```json
{ "message": "How do I preserve volatile memory evidence?" }
```

Response:
```json
{ "reply": "...assistant answer..." }
```
