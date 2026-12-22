⚙️ OpsPilot AI

Autonomous IT Incident Investigation and Remediation Agent

OpsPilot AI is an AI-powered IT Operations Agent designed to investigate simulated IT infrastructure incidents, analyse server logs and system metrics, identify possible root causes, retrieve relevant technical knowledge, and recommend appropriate solutions.

The project combines Generative AI, Retrieval-Augmented Generation (RAG), AI agents, tool calling, and workflow orchestration to demonstrate an intelligent IT incident investigation and controlled remediation system.

This is a fictional portfolio demonstration built entirely with synthetic data.

⸻

1. Project Objectives

* Automate IT incident investigation.
* Analyse synthetic server and application logs.
* Examine system metrics.
* Identify possible incident root causes.
* Retrieve relevant technical solutions using RAG.
* Use AI agents and tool calling for investigation.
* Recommend appropriate remediation actions.
* Require human approval before remediation.
* Execute remediation only in a controlled sandbox.
* Verify simulated remediation results.
* Generate incident reports.

⸻

2. Key Features

Intelligent Incident Investigation

Investigates simulated IT incidents using incident details, server logs, and system metrics.

RAG-Based Knowledge Retrieval

Uses embeddings and FAISS vector search to retrieve relevant technical runbooks.

AI Agent and Tool Calling

Uses a local LLM and registered tools to collect incident information and support multi-step investigation.

Root Cause Analysis

Analyses available technical evidence and generates possible root causes and recommendations.

Human Approval Workflow

Requires human approval before proceeding with simulated remediation.

Sandbox Remediation

Executes allowlisted remediation actions in a controlled simulation rather than modifying real infrastructure.

Verification and Reporting

Checks simulated remediation outcomes and produces incident investigation results.

Streamlit Dashboard

Provides an interface to view incidents, priorities, AI recommendations, and system information.

FastAPI

Exposes read-only API endpoints for incident records, metrics, logs, and runbooks.

Automated Testing

Uses Pytest to validate API functionality.

Docker

Packages the Streamlit dashboard and its Python dependencies into a Docker container.

⸻

3. Technology Stack

Technology	Purpose
Python	Core programming language
Ollama	Local LLM execution
Llama 3.2 1B	Local language model
Nomic Embed Text	Local embedding model
LangChain	LLM integration and tools
LangGraph	Agent workflow orchestration
Sentence Transformers	Text embeddings
FAISS	Vector similarity search
NumPy	Numerical operations
Pandas	Data processing
Streamlit	Interactive dashboard
FastAPI	API development
Uvicorn	API server
Pytest	Automated testing
Docker	Containerization

⸻

4. System Architecture

The project follows an incident investigation and controlled remediation workflow.

1. Incident data is loaded.
2. Synthetic logs and metrics are collected.
3. The AI agent investigates the incident using available tools.
4. Relevant technical knowledge is retrieved through FAISS.
5. The system identifies possible root causes.
6. AI-generated recommendations are presented.
7. Human approval is requested.
8. Approved actions are executed in the sandbox.
9. Simulated results are verified.
10. Investigation results are recorded.

⸻

5. Project Workflow

Incident Detection
↓
Incident Data Collection
↓
Log and Metrics Analysis
↓
AI Agent Investigation
↓
Root Cause Analysis
↓
RAG-Based Knowledge Retrieval
↓
Solution Recommendation
↓
Human Approval
↓
Sandbox Remediation
↓
Verification
↓
Incident Report

⸻

6. Project Structure

OpsPilot_AI/
│
├── data/
│   ├── incidents/
│   ├── logs/
│   ├── metrics/
│   └── runbooks/
│
├── notebooks/
│
├── src/
│   ├── ingestion/
│   ├── diagnostics/
│   ├── agent/
│   ├── tools/
│   ├── remediation/
│   └── evaluation/
│
├── app/
│   ├── __init__.py
│   ├── api.py
│   └── app.py
│
├── tests/
│   └── test_api.py
│
├── docs/
│
├── outputs/
│
├── OpsPilot_Main.ipynb
├── Dockerfile
├── requirements.txt
├── README.md
└── .gitignore

⸻

7. Installation and Setup

Prerequisites

* Python 3.11 or compatible version
* Anaconda or Jupyter Notebook
* Ollama
* Docker Desktop (for container execution)

Install Dependencies

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

Navigate into the project:

cd OpsPilot_AI

Install dependencies:

pip install -r requirements.txt

Set Up Ollama

Install Ollama and download the required local models:

ollama pull llama3.2:1b
ollama pull nomic-embed-text:latest

Ensure Ollama is running before executing the local AI workflow.

⸻

8. Running the Project

Jupyter Notebook

Open the main notebook:

jupyter notebook OpsPilot_Main.ipynb

Run the notebook cells in the required order to execute the investigation workflow.

Streamlit Dashboard

streamlit run app/app.py

Open:

http://localhost:8501

FastAPI

uvicorn app.api:api --reload

Open the API documentation:

http://127.0.0.1:8000/docs

Run Automated Tests

python -m pytest tests/ -v

The six API tests were successfully verified during development.

⸻

9. Docker Execution

Build the Docker image:

docker build -t opspilot-ai .

Run the container:

docker run -p 8501:8501 opspilot-ai

Open the dashboard:

http://localhost:8501

The Docker configuration packages the Streamlit dashboard. The local Ollama model remains outside the container.

⸻

10. Example Synthetic Incidents

The project uses fictional incident records, including:

Incident ID	Incident	Example condition
INC001	High CPU Usage	CPU usage reached 95%
INC002	Application Crash	Application stopped responding
INC003	Database Failure	Database connection timeout
INC004	Low Disk Space	Storage usage reached 92%
INC005	Memory Spike	Memory usage reached 90%

All records are synthetic and created exclusively for demonstration.

⸻

11. Security and Data Safety

OpsPilot AI is a simulated portfolio project.

* No real company infrastructure is connected.
* No production servers are accessed.
* No real employee or customer data is used.
* No real infrastructure remediation is performed.
* Human approval is required before simulated remediation.
* Local AI models are used through Ollama.

⸻

12. Project Limitations

* Incident records and infrastructure data are synthetic.
* The project does not monitor real production infrastructure.
* Remediation actions are simulated.
* Docker currently packages the Streamlit dashboard, not the Ollama model.
* The project is an educational demonstration, not a production IT operations platform.

⸻

13. Future Scope

Potential future improvements include integration with real monitoring systems, enterprise ticketing platforms, additional diagnostic tools, and production infrastructure.

These are future possibilities and are not represented as currently implemented features.

⸻

14. Project Purpose

OpsPilot AI demonstrates practical implementation of Generative AI, RAG, AI agents, tool calling, workflow orchestration, human-in-the-loop approval, API development, automated testing, and Docker-based application deployment.

Project: OpsPilot AI
Category: Generative AI / Agentic AI / IT Operations Automation
Implementation: Python and Local LLMs
Data: Synthetic Demonstration Data