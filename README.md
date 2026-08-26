# DevSecOps Pipeline

A production-grade secure CI/CD pipeline built with GitHub Actions.

## Pipeline Stages

| Stage | Tool | Purpose |
|---|---|---|
| SAST | Semgrep | Static code analysis - finds security bugs in source code |
| Dependency Scan | Snyk | Finds CVEs in Python dependencies |
| IaC Scan | Checkov | Scans Dockerfile and GitHub Actions for misconfigurations |
| Build | Docker | Containerizes the application |
| Image Scan | Trivy | Finds CVEs in the container image |
| DAST | OWASP ZAP | Dynamic scan - attacks the running app like a real attacker |
| Sign | Cosign | Signs the image to prevent supply chain attacks |
| Deploy | kubectl | Rolling deployment to Kubernetes |

## Security Features

- Non-root container user
- Security headers on all responses (CSP, HSTS, X-Frame-Options, etc.)
- Secrets managed via HashiCorp Vault
- Image signed with Cosign for supply chain security
- Network policies restricting pod-to-pod communication
- RBAC with least privilege service accounts
- PodSecurity standards enforced at namespace level
- Falco runtime threat detection

## Tech Stack

- **App**: Python Flask
- **Container**: Docker (python:3.12-slim)
- **Orchestration**: Kubernetes (kind for local, EKS for production)
- **CI/CD**: GitHub Actions
- **Security scanning**: Semgrep, Snyk, Trivy, ZAP, Checkov
- **Secrets**: HashiCorp Vault
- **Supply chain**: Cosign + Sigstore

## Running locally

```bash
pip install -r requirements.txt
python3 app.py
```

## Running the pipeline

Push to main branch — all security gates run automatically.
