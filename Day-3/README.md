# 🚀 AWS Zero to Hero – Day 3

## 📘 Topic: Amazon EC2 & Jenkins Deployment

---

## 🌐 Introduction to EC2
**What is EC2 and why it matters?**
- EC2 is like a **virtual computer in the cloud**.
- You can quickly add or remove servers as needed.
- AWS guarantees **99.99% uptime**.
- Security is built in using the **Nitro System**.
- Save money with options like **Graviton processors**, **Spot Instances**, and **Savings Plans**.

**Use cases:**
- Run applications securely and reliably.
- Handle **high‑performance computing (HPC)** tasks faster.
- Scale up or down in minutes.
- Great for **machine learning, big data, gaming, and analytics**.

---

## 🖥️ EC2 Instance Types
Different instance families are designed for different needs:

- **General Purpose** → Balanced (web servers, small databases, dev/test).
- **Compute Optimized** → More CPU power (batch jobs, gaming, scientific modeling).
- **Memory Optimized** → Lots of RAM (in‑memory DBs, analytics).
- **Storage Optimized** → Fast read/write (data warehouses, logs).
- **Accelerated Computing** → Special hardware like GPUs/FPGAs (ML, graphics, HPC).

👉 For full details, check [AWS EC2 Instance Types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html).

**Instance family codes (shortcuts):**
- `C` = Compute  
- `M` = General purpose  
- `R` = Memory  
- `G/P` = GPU  
- `T` = Low‑cost burstable  
- `X/U` = Extra/Ultra memory  
- Plus suffixes like `a` (AMD), `g` (Graviton), `i` (Intel), `d` (local storage), `n` (network optimized).

---

## ⚙️ EC2 Basics
- EC2 = virtual servers called **instances**.
- Key parts:
  - **AMI** → the base image (like Ubuntu, Windows).
  - **Instance type** → defines CPU, memory, storage.
  - **Instance states** → running, stopped, terminated.
- Pricing models:
  - **On‑Demand** → pay per hour.
  - **Reserved** → cheaper if you commit long‑term.
  - **Spot** → cheapest, but can be interrupted.

---

## 🚀 Launching an EC2 Instance
Steps in the AWS Console:
1. Choose an AMI (e.g., Ubuntu).
2. Pick an instance type (e.g., t2.micro for Free Tier).
3. Configure network and storage.
4. Set up **Security Groups** (firewall rules).
5. Create a **Key Pair** for SSH access.

---

## 🔧 Managing EC2 Instances
- Start, stop, or terminate when needed.
- Monitor CPU, memory, and network usage.
- Connect securely using **SSH**.
- Troubleshoot if something fails (e.g., check SG rules, logs).

---

## 🛠 Hands-On Project: Deploy Jenkins on EC2

### Step 1: Launch EC2 Instance
- AMI: Ubuntu
- Instance type: t2.micro (Free Tier)
- Configure Security Group → Allow SSH (22) & Jenkins (8080)

### Step 2: Connect via SSH
```bash
ssh -i my-key.pem ubuntu@<ElasticIP>

sudo apt update
sudo apt install openjdk-11-jdk -y
wget -q -O - https://pkg.jenkins.io/debian-stable/jenkins.io.key | sudo apt-key add -
sudo sh -c 'echo deb http://pkg.jenkins.io/debian-stable binary/ > /etc/apt/sources.list.d/jenkins.list'
sudo apt update
sudo apt install jenkins -y
sudo systemctl start jenkins
sudo systemctl enable jenkins
sudo cat /var/lib/jenkins/secrets/initialAdminPassword


