# Wisecow – Kubernetes Deployment with CI/CD and TLS

A containerized deployment of the Wisecow application using Docker and Kubernetes, with automated image build and push through GitHub Actions and continuous deployment to a Kubernetes cluster.

## Project Overview

This project includes:

- Docker containerization of the Wisecow application.
- Kubernetes Deployment and Service.
- NGINX Ingress for external access.
- HTTPS/TLS configuration.
- GitHub Actions workflow for automated Docker image build and push.
- Continuous Deployment using a self-hosted GitHub Actions runner.

## Technology Stack

- Docker
- Kubernetes
- GitHub Actions
- GitHub Container Registry (GHCR)
- NGINX Ingress Controller
- Python
- OpenSSL

## Repository Structure

```text
wisecow-assessment/
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── Dockerfile
├── server.py
├── wisecow.sh
├── deployment.yaml
├── service.yaml
├── ingress.yaml
├── openssl.cnf
├── .gitignore
├── README.md
└── LICENSE
```

## Prerequisites

- Docker Desktop
- Kubernetes enabled in Docker Desktop
- kubectl
- Git
- GitHub account
- NGINX Ingress Controller

## 1. Build and Run with Docker

Build the Docker image:

```bash
docker build -t wisecow:v3 .
```

Run the container:

```bash
docker run -d --name wisecow-v3 -p 4503:4499 wisecow:v3
```

Open the application:

```text
http://localhost:4503
```

## 2. Kubernetes Deployment

Apply the Kubernetes Deployment:

```bash
kubectl apply -f deployment.yaml
```

Apply the Kubernetes Service:

```bash
kubectl apply -f service.yaml
```

Check the deployment:

```bash
kubectl get deployments
kubectl get pods
kubectl get services
```

Check rollout status:

```bash
kubectl rollout status deployment/wisecow
```

## 3. Container Registry

The Docker image is published to GitHub Container Registry:

```text
ghcr.io/rohini-09/wisecow:latest
```

A Kubernetes image pull secret named `ghcr-secret` is used to authenticate with the private container registry.

The registry credentials are kept outside the repository.

## 4. HTTPS and TLS Configuration

NGINX Ingress is configured to expose the Wisecow application over HTTPS.

### TLS Certificate Generation

The project uses OpenSSL to create a local Certificate Authority (CA) and a server certificate for `wisecow.local`.

The configuration is defined in `openssl.cnf`.

Run these commands from the project directory:

**Step 1: Generate the local CA private key and certificate**

```powershell
openssl req -x509 -newkey rsa:2048 -nodes -keyout ca.key -out ca.crt -days 365 -config openssl.cnf -extensions v3_ca
```

**Step 2: Generate the server private key and certificate signing request**

```powershell
openssl req -new -newkey rsa:2048 -nodes -keyout tls.key -out server.csr -config openssl.cnf
```

**Step 3: Sign the server certificate using the local CA**

```powershell
openssl x509 -req -in server.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out tls.crt -days 365 -sha256 -extfile openssl.cnf -extensions v3_server
```

**Step 4: Create or update the Kubernetes TLS secret**

```powershell
kubectl create secret tls wisecow-tls --cert=tls.crt --key=tls.key --dry-run=client -o yaml | kubectl apply -f -
```

**Step 5: Apply the Ingress configuration**

```powershell
kubectl apply -f ingress.yaml
```

### Local HTTPS Access

Add the following entry to the Windows hosts file:

```text
127.0.0.1 wisecow.local
```

Import `ca.crt` into:

Current User → Trusted Root Certification Authorities.

Open the application:

```text
https://wisecow.local
```

The local CA certificate must be trusted by the browser's operating system to avoid certificate warnings.

**Security:** Never commit `ca.key`, `tls.key`, certificates, or registry credentials to GitHub. These files are excluded through `.gitignore`.

This local CA setup is intended for development and assessment testing, not public production trust.

## 5. GitHub Actions – CI/CD

The workflow is defined in:

```text
.github/workflows/ci-cd.yml
```

### Continuous Integration

On every push to the `main` branch, GitHub Actions:

1. Checks out the repository.
2. Authenticates with GitHub Container Registry.
3. Builds the Docker image.
4. Pushes the image to GHCR.

### Continuous Deployment

After the image build succeeds:

1. The deploy job runs on a self-hosted Windows runner.
2. The runner accesses the local Kubernetes cluster.
3. Kubernetes Deployment is restarted.
4. The workflow checks the rollout status.

The self-hosted runner must be online and have access to the Kubernetes cluster for deployment to work.

## 6. Verification

Check the Kubernetes deployment:

```bash
kubectl get pods
kubectl get services
kubectl get ingress
kubectl rollout status deployment/wisecow
```

Open the HTTPS endpoint:

```text
https://wisecow.local
```

## 7. Security

The following files and credentials must not be committed:

- `ca.key`
- `tls.key`
- `ca.crt`
- `tls.crt`
- `server.csr`
- GitHub Personal Access Tokens
- Registry credentials

These files are excluded using `.gitignore`.

## Expected Result

The Wisecow application runs as a containerized Kubernetes application, is accessible through an HTTPS Ingress, and supports automated image building and Kubernetes deployment through GitHub Actions.

---