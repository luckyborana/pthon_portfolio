# Consulting by Lucky Borana - DevOps & Cloud Advisory

A responsive, modern portfolio and consulting web application built with **FastAPI**, **Jinja2 templates**, and interactive frontend components tailored for DevOps engineering and cloud infrastructure consulting.

---

## Features

- **Interactive Terminal UI**: Simulated Bash shell showing IaC/Kubernetes health checks.
- **Dynamic Skills Filtering**: Categorized view for CI/CD, Cloud/Containers, and IaC tooling.
- **Engagement Inquiry Form**: Captures consultation requests with structured Pydantic validation.
- **FastAPI Backend**: Clean routing and template rendering with automatic Swagger documentation at `/docs`.

---

## Project Structure

```text
consulting-by-lucky-python/
├── main.py              # FastAPI app, routing, and form handler
├── requirements.txt     # Python dependencies
├── README.md            # Project setup & run documentation
└── templates/
    └── index.html       # Jinja2 template with embedded styles & JS
```

---

## Getting Started

### 1. Prerequisites
- Python 3.9+
- `pip`

### 2. Setup Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate on Linux/macOS
source venv/bin/activate

# Activate on Windows
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
uvicorn main:app --reload --port 8000
```

Open your browser and navigate to:
- **Landing Page**: [http://localhost:8000](http://localhost:8000)
- **Interactive API Docs (Swagger)**: [http://localhost:8000/docs](http://localhost:8000/docs)
