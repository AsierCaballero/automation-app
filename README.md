# Automation App

[![Python](https://img.shields.io/badge/python-3.11+-blue?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/docker-ready-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
[![License](https://img.shields.io/github/license/AsierCaballero/automation-app?color=blue)](LICENSE)
[![CI](https://img.shields.io/github/actions/workflow/status/AsierCaballero/automation-app/ci.yml?branch=main&logo=github&logoColor=white)](https://github.com/AsierCaballero/automation-app/actions)

DevOps automation with CLI and web dashboard.

## Features

- **CLI interface** - manage tasks, authentication, and scheduling from the terminal
- **Web dashboard** - real-time monitoring and task management via browser
- **REST API** - full CRUD for tasks with JSON responses
- **Cron scheduling** - schedule tasks using standard cron expressions
- **Docker support** - ready-to-use containers for dev and production
- **Kubernetes manifests** - deploy on any K8s cluster
- **Terraform module** - deploy to AWS ECS Fargate
- **Authentication** - user management with JWT tokens

## Quick Start

### Docker (recommended)

```bash
docker-compose up -d
```

### Production Docker

```bash
docker-compose -f docker-compose.prod.yml up -d
```

### Local

```bash
pip install -r requirements.txt
python cli.py web serve
```

## CLI Commands

```bash
# Web dashboard
python cli.py web serve --host 0.0.0.0 --port 8000

# Database initialization
python cli.py web init

# Authentication
python cli.py auth login --username admin
python cli.py auth logout
python cli.py auth add-user --username jdoe --email j@doe.com --password secret

# Task management
python cli.py task add backup "tar -czf backup.tar.gz ./data"
python cli.py task list
python cli.py task run --name backup
python cli.py task logs backup
python cli.py task delete backup
python cli.py task enable backup
python cli.py task disable backup
python cli.py task schedule --task backup --cron "0 2 * * *"

# Task details
python cli.py task show backup
python cli.py task schedules
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks` | List tasks |
| POST | `/tasks` | Create task |
| GET | `/tasks/{name}` | Get task |
| POST | `/tasks/{name}/run` | Execute task |
| DELETE | `/tasks/{name}` | Delete task |

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `sqlite:///./automation.db` | Database connection |
| `APP_PORT` | `8000` | Application port |
| `LOG_LEVEL` | `INFO` | Log level |
| `DEFAULT_TIMEOUT` | `300` | Task timeout (seconds) |

## Docker Volumes

- `./data` - Database and persistent data
- `./scripts` - Custom scripts
- `./logs` - Application logs

## Kubernetes

Kubernetes manifests are available in the `k8s/` directory:

```bash
# Deploy to Kubernetes
kubectl apply -k k8s/

# The app will be accessible at http://automation.local
```

Includes Deployment (2 replicas), Service (ClusterIP), Ingress, ConfigMap, and Kustomization.

## Terraform

A Terraform module for AWS ECS Fargate deployment is in `terraform/`:

```bash
cd terraform
terraform init
terraform plan -var="vpc_id=vpc-xxxxx" -var="subnet_ids=[\"subnet-xxxxx\"]"
terraform apply
```

The module creates ECS cluster, task definition, service, security group, IAM role, and CloudWatch logging.

## Project Structure

```
automation-app/
├── app/           # Application core
├── cli/           # CLI commands (refactored from cli.py)
├── k8s/           # Kubernetes manifests
├── terraform/     # Terraform module
├── tests/         # Test suite
└── docs/          # Documentation
```

## Testing

```bash
pytest tests/ -v
```
