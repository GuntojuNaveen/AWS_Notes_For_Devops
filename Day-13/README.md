# 🚀 Day 13 – CI/CD Pipeline with Jenkins and Argo CD

## 🎯 Goal
Understand how **Continuous Integration (CI)** and **Continuous Delivery (CD)** work together using **Jenkins + Argo CD** on AWS and Kubernetes.
---

## 🧠 Concepts Explained

### 🔹 Continuous Integration (CI)
Developers push code to **Git Repository** (GitHub / CodeCommit).  
**Jenkins** automatically triggers a pipeline.

**Pipeline Stages:**
1. 🧩 Checkout Code – Pull latest code from Git  
2. 🧪 Build & Unit Test – Compile and test the application  
3. 🔍 Code Scan – Run static analysis (SonarQube / Trivy)  
4. 🐳 Image Build – Create Docker image  
5. 🧫 Image Scan – Check image vulnerabilities  
6. 📤 Image Push – Push image to registry (ECR / Docker Hub)  
7. 📝 Update K8s Manifests – Modify deployment YAML with new image tag  

> 💡 *CI ensures every commit is tested, scanned, and packaged automatically.*

---
### 🔹 Continuous Delivery (CD)
- **Helm Charts** manage Kubernetes manifests  
- **Argo CD** continuously monitors the Git repo  
- When manifests are updated, Argo CD syncs changes to the **Kubernetes Cluster**  
- Deployment happens automatically — no manual `kubectl apply` needed  

> 💡 *CD ensures every validated build is deployed safely and consistently.*

---

## 🧩 Tools Used

| Stage | Tool | Purpose |
|--------|------|----------|
| Source | Git / CodeCommit | Store application code |
| CI | Jenkins | Automate build and test |
| Container | Docker | Build and store images |
| CD | Argo CD | Deploy to Kubernetes |
| Orchestration | Kubernetes | Run containers |
| Packaging | Helm | Manage manifests and versions |

---

---

## 🧠 Key Takeaways
- Here Jenkins implement the CI and invoke the CD.
- Jenkins handles **CI**, Argo CD handles **CD**  
- Git is the **single source of truth** for both code and manifests  
- Every commit → automated build → secure image → auto deployment  
- This setup achieves **end‑to‑end automation** from developer to production  

---

## 📸 Architecture Diagram

![Jenkins + Argo CD CI/CD Pipeline](../images/cicd_image.png)

## ⚖️ Jenkins vs AWS CodePipeline

| Feature            | Jenkins (Open Source)                          | AWS CodePipeline (Managed Service)              |
|--------------------|------------------------------------------------|------------------------------------------------|
| **Setup**          | Manual installation, plugins, server config    | Fully managed, minimal setup                   |
| **Flexibility**    | Huge plugin ecosystem, supports multi‑cloud    | Tight integration with AWS services only       |
| **Scalability**    | Requires infra scaling & agent management      | Auto‑scales with AWS infrastructure            |
| **Maintenance**    | Needs patching, upgrades, monitoring           | AWS handles updates and reliability            |
| **Cost Model**     | Free software, but infra & ops costs apply     | Pay‑as‑you‑go per pipeline execution           |
| **Security**       | Custom setup with plugins & scripts            | IAM roles & policies built‑in                  |
| **Monitoring**     | Requires plugins (e.g., Prometheus, ELK)       | Native CloudWatch + SNS alerts                 |
| **Best For**       | Hybrid/multi‑cloud, complex custom workflows   | AWS‑centric teams needing simplicity & speed   |

---

### 🧠 Key Insight
- **Jenkins = flexibility, but you manage infra.**  
- **CodePipeline = simplicity, AWS manages infra.**  

