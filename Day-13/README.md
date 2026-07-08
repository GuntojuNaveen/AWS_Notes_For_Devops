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
- Jenkins handles **CI**, Argo CD handles **CD**  
- Git is the **single source of truth** for both code and manifests  
- Every commit → automated build → secure image → auto deployment  
- This setup achieves **end‑to‑end automation** from developer to production  

---

## 📸 Architecture Diagram
*(Insert your pipeline diagram image here)*  
Example:  
```markdown
![Jenkins + Argo CD CI/CD Pipeline](images/day13-cicd-architecture.png)
```
