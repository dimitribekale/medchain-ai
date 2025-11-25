# MedChain AI - LLM-Based Multi-Agent Healthcare System

[![CI/CD](https://github.com/yourusername/medchain-ai/workflows/CI/badge.svg)](https://github.com/yourusername/medchain-ai/actions)
[![Coverage](https://img.shields.io/badge/coverage-90%25-brightgreen)](./coverage)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A hybrid blockchain-microservices system where specialized AI agents coordinate patient care, manage medical records, and ensure transparent, HIPAA-compliant healthcare delivery.

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                   API Gateway (FastAPI)                      │
│              Authentication • Rate Limiting • Routing        │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────┴────────────────────────────────────────┐
│              Agent Orchestrator (LangChain)                  │
│         Multi-Agent Coordination • Task Management           │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────┴────────────────────────────────────────┐
│              Specialized Agent Microservices                 │
│  [Diagnosis] [Records] [Consent] [Pharmacy] [Analytics]     │
└────────────────────┬────────────────────────────────────────┘
                     │
        ┌────────────┴──────────────┐
        │                           │
┌───────▼──────────┐    ┌──────────▼─────────────┐
│  PostgreSQL +    │    │   Solana Blockchain    │
│  ChromaDB + IPFS │    │   (Audit & Consent)    │
└──────────────────┘    └────────────────────────┘
```

## Features

- **Multi-Agent System**: Specialized LLM agents for diagnosis, records, consent, pharmacy, and more
- **Blockchain Integration**: Solana-based consent management and audit trails
- **Open Source Models**: Ollama (Llama 3.1), HuggingFace (BioBERT, ClinicalBERT)
- **HIPAA Compliant**: End-to-end encryption, audit logging, role-based access control
- **Microservices Architecture**: Scalable, maintainable, independently deployable services
- **Production Ready**: Comprehensive testing, CI/CD, monitoring, and documentation

## Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **LLM Inference** | Ollama, Ollama Cloud | Local and distributed model serving |
| **Medical Models** | BioBERT, ClinicalBERT | Specialized healthcare NLP |
| **Agent Framework** | LangChain | Multi-agent orchestration |
| **Vector DB** | ChromaDB | RAG and semantic search |
| **Web Framework** | FastAPI | High-performance async APIs |
| **Database** | PostgreSQL | Relational data storage |
| **Cache/Queue** | Redis + Celery | Distributed task processing |
| **Blockchain** | Solana | Consent and audit trail |
| **Storage** | IPFS | Decentralized file storage |
| **Container** | Docker + K8s | Orchestration and deployment |

## Project Structure

```
medchain-ai/
├── services/              # Microservices
│   ├── api-gateway/       # API Gateway service
│   ├── agent-orchestrator/ # Multi-agent coordinator
│   ├── diagnosis-service/ # Diagnosis assistant agent
│   ├── records-service/   # Medical records management
│   ├── consent-service/   # Consent management
│   ├── blockchain-service/ # Solana integration
│   ├── pharmacy-service/  # Drug interaction checking
│   └── analytics-service/ # Data analytics
├── shared/                # Shared libraries
│   ├── models/            # Pydantic models
│   ├── utils/             # Common utilities
│   ├── config/            # Configuration management
│   └── exceptions/        # Custom exceptions
├── infrastructure/        # Infrastructure as Code
│   ├── docker/            # Docker configurations
│   ├── kubernetes/        # K8s manifests
│   ├── terraform/         # Cloud infrastructure
│   └── monitoring/        # Prometheus, Grafana
├── tests/                 # End-to-end tests
├── scripts/               # Utility scripts
├── docs/                  # Documentation
└── .github/workflows/     # CI/CD pipelines
```

## Quick Start

### Prerequisites

- Python 3.11+
- Docker & Docker Compose
- Ollama (for local LLM inference)
- Node.js 18+ (for Solana CLI)

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/medchain-ai.git
cd medchain-ai

# Install dependencies
make install

# Set up environment
cp .env.example .env
# Edit .env with your configuration

# Start infrastructure services
make infra-up

# Run database migrations
make migrate

# Start all services
make dev
```

### Using Ollama

```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Pull required models
ollama pull llama3.1:8b
ollama pull mistral:7b
ollama pull qwen2.5-coder:7b

# Start Ollama server (runs on http://localhost:11434)
ollama serve
```

### Running Tests

```bash
# Run all tests
make test

# Run with coverage
make test-cov

# Run specific service tests
make test-service SERVICE=diagnosis-service

# Run linting and type checking
make lint
make typecheck
```

## Development

### Code Quality Standards

This project follows strict code quality standards:

- **Formatting**: Black (line length: 100)
- **Linting**: Ruff (replaces flake8, isort, pyupgrade)
- **Type Checking**: MyPy (strict mode)
- **Testing**: pytest with >90% coverage requirement
- **Security**: Bandit for security scanning
- **Pre-commit**: Automated checks before commit

### Pre-commit Hooks

```bash
# Install pre-commit hooks
pre-commit install

# Run manually
pre-commit run --all-files
```

### Architecture Principles

1. **SOLID Principles**: Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion
2. **Clean Architecture**: Separation of concerns, dependency inversion
3. **Domain-Driven Design**: Bounded contexts, aggregates, repositories
4. **12-Factor App**: Configuration, dependencies, backing services, etc.
5. **API-First**: OpenAPI/Swagger specifications

## API Documentation

Each service exposes OpenAPI documentation:

- API Gateway: http://localhost:8000/docs
- Agent Orchestrator: http://localhost:8001/docs
- Diagnosis Service: http://localhost:8002/docs
- Records Service: http://localhost:8003/docs
- Blockchain Service: http://localhost:8004/docs

## Monitoring & Observability

- **Metrics**: Prometheus (http://localhost:9090)
- **Visualization**: Grafana (http://localhost:3000)
- **Logs**: ELK Stack or Loki
- **Tracing**: OpenTelemetry + Jaeger
- **Health Checks**: /health and /readiness endpoints

## Security

- **Authentication**: JWT with RS256
- **Authorization**: Role-Based Access Control (RBAC)
- **Encryption**: AES-256-GCM (at rest), TLS 1.3 (in transit)
- **Secrets**: Environment variables, never in code
- **HIPAA**: Comprehensive audit logs on blockchain
- **Security Scanning**: Bandit, safety, trivy

## Contributing

Please read [CONTRIBUTING.md](./CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## License

This project is licensed under the MIT License - see the [LICENSE](./LICENSE) file for details.

## Acknowledgments

- [Ollama](https://ollama.com/) for local LLM inference
- [LangChain](https://www.langchain.com/) for agent framework
- [Solana](https://solana.com/) for blockchain infrastructure
- [HuggingFace](https://huggingface.co/) for medical models
