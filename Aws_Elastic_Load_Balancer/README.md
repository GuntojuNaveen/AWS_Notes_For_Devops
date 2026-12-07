# AWS Elastic Load Balancer

## Why do we need a Load Balancer?
Suppose we have:
```
Users
  |
EC2 Instance
```
## Problems:
```
If EC2 crashes -->  Application Down
If traffic increases --> Server Overloaded
```
Single Point of Failure

## Solution:
```
Users
  |
Load Balancer
 /   \
EC2  EC2
```
Load Balancer distributes traffic across multiple servers.
***********
## 2. What is ELB?
ELB (Elastic Load Balancer) is an AWS service that automatically distributes incoming traffic across multiple targets such as EC2 instances, ECS tasks, EKS pods, and IP addresses.

## 3. Benefits of Load Balancer
- High Availability
- Fault Tolerance
- Better Performance
- Auto Scaling Support
- No Single Point of Failure
- Health Checks

## 4. Types of Load Balancers
```
ELB
 |
 |-- ALB (Application Load Balancer)
 |
 |-- NLB (Network Load Balancer)
 |
 |-- GWLB (Gateway Load Balancer)
 |
 |-- CLB (Classic Load Balancer)
```
***********
## Application Load Balancer (ALB)

## 5. What is ALB?
- Works at Layer 7 (Application Layer)
- Supports HTTP and HTTPS traffic
- Most commonly used load balancer

## 6. Path-Based Routing
ALB can route traffic based on URL path.
## Example:
```
/users   --> User Service
/orders  --> Order Service
/payments --> Payment Service
```
Useful for microservices architecture.

## 7. Host-Based Routing
### Example:
```
api.company.com --> Backend 1
```
```
admin.company.com --> Backend 2
```
ALB supports host-based routing.

## 8. Use Cases of ALB
- Web Applications
- REST APIs
- Microservices
- Kubernetes Ingress
- HTTP/HTTPS Applications
**********************
## Network Load Balancer (NLB)

## 9. What is NLB?
- Works at Layer 4 (Transport Layer)
- Supports TCP, UDP, TLS
- Designed for high-performance applications

## 10. Features of NLB
- Extremely High Performance
- Low Latency
- Supports Static IP
- Can handle millions of requests

## 11. Use Cases of NLB
- Banking Applications
- Gaming Applications
- Financial Trading Systems
- High Traffic Applications
***************
## Gateway Load Balancer (GWLB)

## 12. What is GWLB?
- Used to distribute traffic across security appliances.
- Works at Layer 3 and Layer 4.

## 13. GWLB Use Cases
- Firewalls
- Intrusion Detection Systems (IDS)
- Intrusion Prevention Systems (IPS)
- Deep Packet Inspection

## Architecture:
```
Users
  |
GWLB
  |
Firewall
  |
Application
```
- Primarily Layer 3 (Network Layer)
- Uses Layer 4 attributes for flow handling
***********
## Classic Load Balancer (CLB)
## 14. What is CLB?
- Older generation AWS Load Balancer
- Supports HTTP, HTTPS, TCP
- Mostly replaced by ALB and NLB

## Target Groups
## 15. What is a Target Group?
- Load Balancer sends traffic to Target Groups.
### Example:
```
Target Group
 |
 |-- EC2-1
 |-- EC2-2
 |-- EC2-3
 ```
Targets can be:
```
EC2 Instances
ECS Tasks
EKS Pods
IP Addresses
```
## Health Checks
## 16. What are Health Checks?
Load Balancer continuously checks:
```
Is the server healthy?
```
Traffic is automatically stopped to unhealthy servers.
******************
## ALB vs NLB vs GWLB
| Feature | ALB | NLB | GWLB |
|----------|----------|----------|----------|
| Layer | 7 | 4 | 3/4 |
| Protocols | HTTP, HTTPS | TCP, UDP, TLS | Any IP Traffic |
| Routing | Path/Host Based | Port Based | Security Routing |
| Static IP | No | Yes | Yes |
| Use Case | Web Apps | High Performance Apps | Security Appliances |

**Load Balancer sits between users and servers, distributes traffic, performs health checks, and ensures high availability of applications.**
****

## step‑by‑step flow of what happens after a user’s request passes through an AWS load balancer until it reaches the server

### 🧭 1. User Request (Layer 7 – Application)
- A customer opens a website (e.g., https://flipkart.com).
- The browser sends an HTTP/HTTPS request to the domain.
- DNS resolves the domain to the public IP of the load balancer.

### 🌐 2. Load Balancer Stage

Application Load Balancer (ALB – Layer 7)
- The ALB receives the request and inspects the HTTP headers, URL path, and host name.
- It decides which target group (microservice or container) should handle the request.

### Example:
- /products → Product service target group
- /checkout → Payment service target group
- ALB may terminate SSL (decrypt HTTPS) and forward plain HTTP to backend servers.

Network Load Balancer (NLB – Layer 4)
- If the traffic is TCP/UDP, NLB routes it based on IP address and port.
- It doesn’t look at the content — just forwards packets to the right backend.
- Ideal for low‑latency, high‑throughput systems like payment gateways or IoT.

### 🚦 3. Routing Inside AWS (Layer 3 – Network)

- The load balancer forwards traffic to the private IP of EC2 instances or containers.
- AWS VPC routing tables decide which subnet and instance receive the packets.
- Security groups and network ACLs check permissions (allow/deny rules).


### 🔗 4. Data Link Layer (Layer 2)

- The packets move between network interfaces using MAC addresses.
- AWS handles this virtually inside the VPC — it’s invisible to you but ensures correct delivery between ENIs (Elastic Network Interfaces).

### ⚙️ 5. Physical Layer (Layer 1)

- The data is transmitted as electrical or optical signals through AWS’s physical infrastructure — cables, switches, routers.

### 🖥️ 6. Server Processing

- The EC2 instance or container receives the request.
- The web server (e.g., Nginx, Apache, Node.js) processes it.
- The application logic runs, possibly querying a database (RDS, DynamoDB) or cache (Redis, ElastiCache).
- The server sends a response back up the stack — through the same layers in reverse.

🔁 7. Response Path

- The response travels from the server → load balancer → internet → user’s browser.
- Each layer reverses its role:
- Physical → Data Link → Network → Transport → Application.
- The browser renders the page for the user.

### Cross-Zone Load Balancing
suppose
```
AZ-A
  EC2-1
  EC2-2

AZ-B
  EC2-3
```
Traffic
```
100 users
```

Without Cross-Zone
```
AZ-A gets 50
AZ-B gets 50
EC2-3 overloaded
```
With Cross-Zone Enabled
Traffic distributed evenly across targets.
```
33 Requests -> EC2-1
33 Requests -> EC2-2
34 Requests -> EC2-3
```
## Quick Revision Notes
```
ELB              -> Distributes traffic across servers
ALB              -> Layer 7, HTTP/HTTPS routing
NLB              -> Layer 4, TCP/UDP high performance
GWLB             -> Load balancer for firewalls
Listener         -> Port/protocol receiving traffic
Listener Rule    -> Determines routing destination
Target Group     -> Collection of backend servers
Health Check     -> Verifies server availability
Stickiness       -> Same user stays on same server
TLS Termination  -> ALB handles HTTPS encryption
Certificate      -> SSL/TLS identity for domain
Cross-Zone LB    -> Equal distribution across all AZs
```
****
![image](osi_model.png)

