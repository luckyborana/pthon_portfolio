from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from typing import Optional

app = FastAPI(
    title="Consulting by Lucky Borana",
    description="DevOps & Cloud Engineering Portfolio/Consulting",
    version="1.0.0"
)

templates = Jinja2Templates(directory="templates")


class InquirySubmission(BaseModel):
    name: str
    email: str
    service_type: str
    message: Optional[str] = None


@app.get("/", response_class=HTMLResponse)
async def serve_portfolio(request: Request):
    context = {
        "request": request,
        "years_experience": "4+",
        "uptime_metric": "99.9%",
        "skills": [
            {"name": "Docker", "category": "cloud"},
            {"name": "Kubernetes (K8s)", "category": "cloud"},
            {"name": "AWS Cloud Architecture", "category": "cloud"},
            {"name": "Jenkins Pipelines", "category": "ci"},
            {"name": "GitHub Actions", "category": "ci"},
            {"name": "GitLab CI", "category": "ci"},
            {"name": "Terraform", "category": "iac"},
            {"name": "Ansible Configuration", "category": "iac"},
            {"name": "Bash & Shell Scripting", "category": "iac"},
            {"name": "Linux Administration", "category": "iac"},
            {"name": "Prometheus & Grafana", "category": "cloud"},
            {"name": "Automated Testing Integration", "category": "ci"},
        ],
        "projects": [
            {
                "title": "Multi-Environment CI/CD Automation",
                "desc": "Constructed automated deployment pipelines with zero-downtime rolling updates and integrated security scanning.",
                "tags": ["GitHub Actions", "Docker", "SonarQube", "Kubernetes"]
            },
            {
                "title": "Automated Cloud Infrastructure (IaC)",
                "desc": "Provisioned repeatable multi-region VPCs, subnets, and autoscaling node groups using declarative configuration.",
                "tags": ["Terraform", "AWS", "Ansible", "Linux"]
            },
            {
                "title": "Enterprise Observability & Alerting",
                "desc": "Deployed centralized logging and metric dashboards with proactive incident alerting rules for mission-critical microservices.",
                "tags": ["Prometheus", "Grafana", "Alertmanager", "ELK Stack"]
            }
        ]
    }
    return templates.TemplateResponse("index.html", context)


@app.post("/inquiry", response_class=HTMLResponse)
async def handle_inquiry(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    service_type: str = Form(...),
    message: str = Form("")
):
    submission = InquirySubmission(
        name=name,
        email=email,
        service_type=service_type,
        message=message
    )
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "success_message": f"Thank you, {submission.name}! Your inquiry for '{submission.service_type}' has been received. Lucky will get back to you shortly.",
            "years_experience": "4+",
            "uptime_metric": "99.9%",
            "skills": [
                {"name": "Docker", "category": "cloud"},
                {"name": "Kubernetes (K8s)", "category": "cloud"},
                {"name": "AWS Cloud Architecture", "category": "cloud"},
                {"name": "Jenkins Pipelines", "category": "ci"},
                {"name": "GitHub Actions", "category": "ci"},
                {"name": "GitLab CI", "category": "ci"},
                {"name": "Terraform", "category": "iac"},
                {"name": "Ansible Configuration", "category": "iac"},
                {"name": "Bash & Shell Scripting", "category": "iac"},
                {"name": "Linux Administration", "category": "iac"},
                {"name": "Prometheus & Grafana", "category": "cloud"},
                {"name": "Automated Testing Integration", "category": "ci"},
            ],
            "projects": [
                {
                    "title": "Multi-Environment CI/CD Automation",
                    "desc": "Constructed automated deployment pipelines with zero-downtime rolling updates and integrated security scanning.",
                    "tags": ["GitHub Actions", "Docker", "SonarQube", "Kubernetes"]
                },
                {
                    "title": "Automated Cloud Infrastructure (IaC)",
                    "desc": "Provisioned repeatable multi-region VPCs, subnets, and autoscaling node groups using declarative configuration.",
                    "tags": ["Terraform", "AWS", "Ansible", "Linux"]
                },
                {
                    "title": "Enterprise Observability & Alerting",
                    "desc": "Deployed centralized logging and metric dashboards with proactive incident alerting rules for mission-critical microservices.",
                    "tags": ["Prometheus", "Grafana", "Alertmanager", "ELK Stack"]
                }
            ]
        }
    )
