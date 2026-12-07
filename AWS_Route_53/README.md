# 🌐 AWS Route 53 – Simple Notes

Amazon Route 53 is AWS’s **DNS (Domain Name System) service**.  
It helps connect domain names (like `example.com`) to AWS resources (like EC2, S3, CloudFront) or even servers outside AWS.

---

## 🚀 What Route 53 Can Do
- Register domains (buy and manage domain names).
- Translate domain names → IP addresses.
- Route traffic to AWS services (EC2, S3, CloudFront, ELB).
- Check health of servers and send traffic only to healthy ones.
- Apply different routing rules to control how users reach your app.

---

## 🛡️ Routing Policies (Simple Explanation)
1. **Simple Routing** → One domain → One server.
2. **Weighted Routing** → Split traffic (e.g., 70% to server A, 30% to server B).
3. **Latency Routing** → Send users to the server closest/fastest for them.
4. **Failover Routing** → Primary server first, backup server if primary fails.
5. **Geolocation Routing** → Send users based on their location (country/region).
6. **Geoproximity Routing** → Similar to geolocation, but lets you shift traffic between regions.
7. **Multivalue Answer Routing** → Return multiple IPs so users can connect to any healthy server.

---

## 📝 Common Record Types
| Record Type | Simple Meaning |
|-------------|----------------|
| **A**       | Domain → IPv4 address |
| **AAAA**    | Domain → IPv6 address |
| **CNAME**   | Domain → another domain name |
| **MX**      | Mail server records |
| **NS**      | Name servers for the domain |
| **TXT**     | Text info (used for verification, email security) |
| **Alias**   | AWS shortcut (domain → AWS resources like ELB, CloudFront, S3) |

---

## 🔍 Health Checks
- Route 53 can check if a server is working.
- If the server fails, traffic is sent to another healthy server.
- Helps keep apps **highly available**.

---

## ⚡ Simple Examples
- Point `mywebsite.com` → EC2 instance IP.
- Host a static site on S3 and connect it with Route 53.
- Use CloudFront with Route 53 for faster global delivery.
- Connect domain → Load Balancer for scaling apps.

---

## ✅ Key Takeaway
- Route 53 = AWS’s DNS + domain manager.  
- Easy way to connect domains to AWS services.  
- Supports smart routing (simple, weighted, latency, failover, geo).  
- Adds health checks for reliability.

### Public Hosted Zone	
- Used for internet-facing domains	
- Accessible from anywhere on internet	
- Example: mybank.com	
- Registered in public DNS

### Private Hosted Zone
- Used only inside VPC
- Accessible only from associated VPCs
- Example: db.internal.local
- Visible only through Route 53 Resolver

```
Simple      → One server
Weighted    → Percentage
Latency     → Fastest region
Failover    → Backup server
Geolocation → Country based
Geoproximity→ Distance based
Multi-value → Multiple healthy IPs
```

## 📊 Route 53 Architecture

![Aws-zero-to-hero-notes](../images/Copilot_20260610_222445.png)
