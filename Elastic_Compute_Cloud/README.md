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


**Instance family codes (shortcuts):**
```
T = Cheap
M = Balanced
C = CPU Heavy
R = RAM Heavy
```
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
```
****
## EC2 components
### 1. Tenancy
Defines whether EC2 shares hardware with others.
```
Physical Server
 ├── Your EC2
 ├── Company A EC2
 └── Company B EC2
```
### 2. Dedicated Instance
AWS ensures your instance runs on hardware dedicated to your account.
```
Physical Server
 ├── Your EC2
 ├── Your EC2
 └── Your EC2
```
### 3. Placement Groups
Control where EC2 instances are placed physically.
```
Cluster = Close Together
Spread = Separate Hardware
Partition = Multiple Groups
```
### 4. Keypairs
these are used for SSH login.
### 5. User Data
A script executed automatically during EC2 startup.
```
#!/bin/bash
yum update -y
yum install httpd -y
systemctl start httpd
```
```
User Data = Startup script.
```
### 5. Instance Metadata
now we have IMDSv1 and IMDSv2 to get the instance metadata in v2 we need to use token to get the metadata.

### 6. Launch Templates
Reusable EC2 configuration template.
```
Launch Template = Reusable EC2 blueprint.
```
### 7. Status Checks
AWS continuously checks EC2 health.
Two major checks:
#### 1. System Status Check
Checks AWS infrastructure. this is AWS side problem.
```
Hardware failure
Power issue
Network issue
Host problem
```
#### 2. Instance Status Check
Checks operating system. this is Your instance problem.
```
Kernel panic
Memory issue
File system corruption
```
### Quick Revision Notes
```
Instance Family     -> Type of EC2 (T, M, C, R)
Tenancy             -> Shared or dedicated hardware
Placement Group     -> Controls EC2 physical placement
Key Pair            -> SSH authentication keys
User Data           -> Startup script executed on boot
Metadata            -> Information about current EC2
IMDSv2              -> Secure metadata service using token
Launch Template     -> Reusable EC2 configuration
Stop                -> Power off instance
Start               -> Power on instance
Reboot              -> Restart operating system
Terminate           -> Delete instance permanently
Status Checks       -> AWS health and OS health checks
```
****





