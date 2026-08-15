# AWS Zero to Hero – Day 2

## 🔐 Identity & Access Management (IAM)

Day 2 focuses on **IAM**, the backbone of security in AWS.  
IAM controls **who can access what** in your AWS account.

---

## 🌟 Key Concepts

### Root User
- Created when you first sign up for AWS.
- Has **full access** to all resources.
- Should **not be used for daily tasks** — only for account setup or emergencies.

### IAM Users
- Individual accounts with credentials (username, password, access keys).
- Permissions are controlled by **policies**.

### IAM Groups
- A way to organize users (e.g., Admins, Developers).
- Permissions applied to the group are automatically given to all users inside it.

### IAM Roles
- Provide **temporary access** with specific permissions.
- Commonly used when AWS services need to interact (e.g., EC2 accessing S3).
- Also used for external identities.

### IAM Policies
- JSON documents that define what actions are allowed or denied.
- Can be attached to users, groups, or roles.

---

## 🛠️ Best Practices (as emphasized by Abhishek)

1. **Don’t use the root account** for everyday work.  
2. **Enable MFA (Multi‑Factor Authentication)** for root and critical IAM users.  
3. Follow the **principle of least privilege** — give only the permissions needed.  
4. Use **groups** to manage permissions instead of assigning them individually.  
5. Use **roles** for service‑to‑service communication.  

---

## 🚀 Hands-On Lab (Day 2)

- Create IAM users for your team.  
- Organize them into groups (Admins, Developers).  
- Attach policies to groups.  
- Create a role for EC2 to access S3.  
- Enable MFA for the root account.  

---

---

## ⚠️ Key Takeaway

IAM is the **security backbone of AWS**.  
Golden rule: **Never use the root account for daily tasks.**  
Always rely on IAM users, groups, and roles with least privilege.

---

## ⏭️ Next Steps

Day 3 → Introduction to **EC2 (Elastic Compute Cloud)**.
