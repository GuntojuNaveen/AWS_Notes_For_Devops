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
*****
# Configure Route 53 with Application Load Balancer (ALB)

## Scenario
Configure `naveen.com` to point to an application running behind an Application Load Balancer.

**Architecture:**

Browser → Route 53 → ALB → EC2 Instances

## Prerequisites
- Domain name: `naveen.com`
- Application Load Balancer already created.
- ALB has at least two Availability Zones.
- Target Group created and EC2 instances registered.
- Target Group health status is `Healthy`.

## Step 1: Create a Route 53 Hosted Zone

1. Login to AWS Console.
2. Search for **Route 53**.
3. Select **Hosted zones**.
4. Click **Create hosted zone**.
5. Enter:
   - Domain name: `naveen.com`
   - Type: Public hosted zone
6. Click **Create hosted zone**.
7. Route 53 automatically creates NS and SOA records.

## Step 2: Update Nameservers at Domain Registrar

1. Open your domain registrar (GoDaddy, Namecheap, etc.).
2. Select `naveen.com`.
3. Open DNS or Nameserver settings.
4. Copy the four NS values from the Route 53 hosted zone.
5. Replace the registrar's existing nameservers with the Route 53 nameservers.
6. Save the changes.

*If your domain was registered through Route 53, this step is normally handled automatically.*

## Step 3: Create an A Record for the ALB

1. Open Route 53.
2. Select **Hosted zones**.
3. Open `naveen.com`.
4. Click **Create record**.
5. Enter:

| Setting | Value |
|---|---|
| Record name | Leave blank |
| Record type | A |
| Alias | Enable |
| Route traffic to | Alias to Application and Classic Load Balancer |
| Region | Select your ALB region |
| Load balancer | Select your ALB |
| Routing policy | Simple routing |

6. Click **Create records**.

## Step 4: Create a Record for www

1. Click **Create record**.
2. Enter:

| Setting | Value |
|---|---|
| Record name | www |
| Record type | A |
| Alias | Enable |
| Route traffic to | Alias to Application and Classic Load Balancer |
| Region | Select your ALB region |
| Load balancer | Select your ALB |
| Routing policy | Simple routing |

3. Click **Create records**.

## Step 5: Verify DNS

Run:

```bash
nslookup naveen.com
nslookup www.naveen.com
```

Open in browser:

```text
http://naveen.com
http://www.naveen.com
```

Both should reach your application through the ALB.

## Final Architecture

```text
             User Browser
                  |
                  |
             naveen.com
                  |
                  |
              Route 53
                  |
             A Alias Record
                  |
                  |
          Application Load Balancer
                  |
             Target Group
              /       \
             /         \
          EC2-1       EC2-2
             \         /
              Application
```

## Important Points

- Route 53 is the DNS service.
- ALB distributes incoming traffic across healthy targets.
- Use an **A record with Alias enabled** to point the domain to an ALB.
- You do not need to copy an ALB IP address.
- ALB DNS names can change their underlying IP addresses.
- Route 53 Alias records can point the root domain (`naveen.com`) to the ALB.
- For HTTPS, configure an SSL/TLS certificate in AWS Certificate Manager and add an HTTPS listener on port 443.

## 📊 Route 53 Architecture

![Aws-zero-to-hero-notes](../images/Copilot_20260610_222445.png)
