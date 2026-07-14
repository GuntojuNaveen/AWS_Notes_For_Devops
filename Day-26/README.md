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


