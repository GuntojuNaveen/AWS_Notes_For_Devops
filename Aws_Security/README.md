# 🔒 AWS Security – Security Groups & NACLs

AWS provides multiple layers of security to protect resources inside its cloud.  
Two key components for network security are **Security Groups** and **Network ACLs (NACLs)**.

---

## 🚀 Security Groups
- Work at the **instance level** (EC2, RDS, etc.).
- Act like a **firewall** for each resource.
- Control **inbound** (incoming) and **outbound** (outgoing) traffic.
- Rules can be based on:
  - Protocols (TCP, UDP, ICMP)
  - Ports (e.g., 22 for SSH, 80 for HTTP)
  - IP addresses / CIDR ranges
- **Stateful** → if inbound traffic is allowed, the response outbound traffic is automatically allowed.
- Changes apply **immediately**.

✅ **Think of Security Groups as guards at each house (instance).**

---

## 🛡️ Network ACLs (NACLs)
- Work at the **subnet level** (boundary of a group of instances).
- Act like a **stateless filter** for traffic entering/leaving the subnet.
- Each subnet can have **one NACL**, but multiple subnets can share the same NACL.
- Rules are checked in **number order** (lowest → highest).
- Each rule defines:
  - Rule number
  - Protocol
  - Action (ALLOW or DENY)
  - Source/Destination IP range
  - Port range
- **Stateless** → inbound and outbound rules must be defined separately.
- Changes may take a little time to propagate.

✅ **Think of NACLs as guards at the colony gate (subnet).**

---

## 📝 Quick Comparison

| Feature            | Security Group (SG) | Network ACL (NACL) |
|--------------------|----------------------|---------------------|
| Level              | Instance             | Subnet              |
| Stateful/Stateless | Stateful             | Stateless           |
| Rules              | Allow only           | Allow + Deny        |
| Association        | Multiple SGs per instance | One NACL per subnet |
| Propagation        | Immediate            | May take time       |

---

## ✅ Key Takeaway
- **Security Groups** = instance-level firewall (stateful).  
- **NACLs** = subnet-level filter (stateless).  
- Use them together for layered security in AWS.

## Project Implemented in the video


![Screenshot 2023-06-29 at 12 14 32 AM](https://github.com/iam-veeramalla/aws-devops-zero-to-hero/assets/43399466/30bbc9e8-6502-438b-8adf-ece8b81edce9)
