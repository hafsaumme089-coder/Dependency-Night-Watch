Dependency Night Watch

AI-Powered Software Dependency Vulnerability Scanner

Dependency Night Watch is a web-based security tool that scans software project dependencies, identifies known vulnerabilities, and provides AI-generated security analysis to help developers understand potential risks.

Features

- Dependency Scanning: Upload a project ZIP file for dependency analysis.
- Vulnerability Detection: Uses the OSV vulnerability database to identify known security issues.
- AI Security Analysis: Uses a locally running Ollama model to explain scan findings.
- Interactive Dashboard: Displays scan results in a React-based interface.
- Scan Reports: Generates JSON reports containing scan results.
- Backend API: Built using FastAPI.

Technology Stack

Component| Technology
Frontend| React, Vite
Backend| Python, FastAPI
Vulnerability Database| OSV API
AI Model| Ollama - Qwen2.5-Coder 7B
API Testing| Swagger UI

Project Structure

Dependency-Night-Watch/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── other backend files
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── other frontend files
│
├── reports/
│   ├── scan-report.json
│   └── scan-report-formatted.json
│
├── uploads/
├── .gitignore
└── README.md

Installation and Setup

1. Clone the Repository

git clone https://github.com/hafsaumme089-coder/Dependency-Night-Watch.git
cd Dependency-Night-Watch

2. Start the Backend

Open PowerShell:

cd backend
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
py -m uvicorn main:app --reload --port 8001

Backend URL:

http://localhost:8001

API documentation:

http://localhost:8001/docs

3. Start the Frontend

Open another terminal:

cd frontend
npm install
npm run dev

Frontend URL:

http://localhost:5173

4. Start Local AI

Install and start Ollama, then make sure the Qwen2.5-Coder model is available:

ollama run qwen2.5-coder:7b

How It Works

1. The user uploads a software project ZIP file.
2. The backend processes the uploaded project.
3. Dependency information is extracted.
4. Dependencies are checked against the OSV vulnerability database.
5. Scan results are generated.
6. The local AI model provides additional explanations.
7. Results are displayed on the dashboard.

Project Goal

The goal of Dependency Night Watch is to make software dependency security easier to understand by combining automated vulnerability scanning with AI-assisted analysis.

Developer

Umme Hafsa

AI & Machine Learning Student

GitHub Repository

https://github.com/hafsaumme089-coder/Dependency-Night-Watch

---

Built as a project for Night Shift 2026.
 Updated project documentation for Night Shift 2026
