# VPC

Imagine you want to set up a private, secure, and isolated area in the cloud where you can run your applications and store your data. This is where a VPC comes into play.

A VPC is a virtual network that you create in the cloud. It allows you to have your own private section of the internet, just like having your own network within a larger network. Within this VPC, you can create and manage various resources, such as servers, databases, and storage.

Think of it as having your own little "internet" within the bigger internet. This virtual network is completely isolated from other users' networks, so your data and applications are secure and protected.

Just like a physical network, a VPC has its own set of rules and configurations. You can define the IP address range for your VPC and create smaller subnetworks within it called subnets. These subnets help you organize your resources and control how they communicate with each other.

To connect your VPC to the internet or other networks, you can set up gateways or routers. These act as entry and exit points for traffic going in and out of your VPC. You can control the flow of traffic and set up security measures to protect your resources from unauthorized access.

With a VPC, you have control over your network environment. You can define access rules, set up firewalls, and configure security groups to regulate who can access your resources and how they can communicate.

![image](https://github.com/iam-veeramalla/aws-devops-zero-to-hero/assets/43399466/12cc10b6-724c-42c9-b07b-d8a7ce124e24)

By default, when you create an AWS account, AWS will create a default VPC for you but this default VPC is just to get started with AWS. You should create VPCs for applications or projects. 
****
## VPC components 

The following features help you configure a VPC to provide the connectivity that your applications need:

## 1. Virtual private clouds (VPC)

    A VPC is a logically isolated virtual network dedicated to your AWS account, the purpose of vpc is to Provide secure, customizable networking for AWS resources like EC2, RDS, and Load Balancers
 ****
 
## 2. Subnets

    1. A subnet is a smaller section inside a VPC.
    2. It divides the VPC’s IP range into smaller parts.
    3. Each subnet is tied to one Availability Zone.
    
    You usually create:
    4. Public subnet → for resources that need internet access.
    5. Private subnet → for resources that stay internal only.
****
## 3. IP addressing

    1. IP addressing means assigning numbers to devices/resources so they can communicate.
    2. In AWS VPC, you define an IP range (CIDR block) when creating the VPC.
    
### Example: 10.0.0.0/16 → gives you many IPs to use inside the VPC.
3. Each subnet gets a portion of that range.
4. AWS supports both IPv4 and IPv6.
5. You can also use Elastic IPs for public access (fixed IPs that don’t change).
****

## 🔒 AWS Security – Security Groups & NACLs

AWS provides multiple layers of security to protect resources inside its cloud.  
Two key components for network security are **Security Groups** and **Network ACLs (NACLs)**.

---

### 🚀 Security Groups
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

### 🛡️ Network ACLs (NACLs)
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
![Screenshot 2023-06-29 at 12 14 32 AM](https://github.com/iam-veeramalla/aws-devops-zero-to-hero/assets/43399466/30bbc9e8-6502-438b-8adf-ece8b81edce9)

****

## 6. Routing

    1. Routing decides where traffic goes inside the VPC.
    2. Managed using Route Tables.
    3. Each subnet is linked to a route table.
    
    Routes can point to:
    4. Local VPC (default)
    5. Internet Gateway (for public access)
    6. NAT Gateway (for private subnet outbound access)
    7. Peering connections / Transit Gateway (for connecting other VPCs or networks)
****

## 7. Gateways 

    1. Internet Gateway (IGW): Connects your VPC to the internet.
    2. NAT Gateway: Lets private subnets go out to the internet securely.
    3. VPN Gateway: Connects your AWS VPC to your on‑premises network using a secure tunnel.
****

## 8. VPC Endpoints

    VPC Endpoints provide private access to AWS services without using the Internet.
Without Endpoint
```
EC2
 |
NAT Gateway
 |
Internet
 |
S3
```
With Endpoint
```
EC2
 |
VPC Endpoint
 |
S3
```
### Benefits
- More secure
- Reduced latency
- No Internet exposure
- Lower NAT Gateway usage
****

## 9. Gateway Endpoint
    Gateway Endpoints are supported only for:
    - Amazon S3
    - DynamoDB
****

## 10. Interface Endpoint
        Interface Endpoints use Elastic Network Interfaces (ENIs) with private IP addresses.
    Common Services
    - Secrets Manager
    - SNS
    - SQS
    - KMS
    - CloudWatch
    - API Gateway
****

## 11. VPC Peering connections

    VPC Peering creates a private connection between two VPCs.
### Example
```
VPC-A (10.0.0.0/16)
        |
     Peering
        |
VPC-B (172.16.0.0/16)
```
### Characteristics
- Private communication
- Uses AWS backbone network
- Low latency
- No Internet required
****  

## 12. Traffic Mirroring

    1. Captures and copies network traffic from ENIs (Elastic Network Interfaces).
    2. Used for monitoring, troubleshooting, or security analysis.
****

## 13. Transit gateways

    Transit Gateway acts as a centralized router for many VPCs and hybrid connections.
Without Transit Gateway
```
VPC1 <-> VPC2
VPC1 <-> VPC3
VPC2 <-> VPC3
...
```
Lots of peering connections become difficult to manage.
With Transit Gateway
```
          Transit Gateway
            /    |    \
           /     |     \
        VPC1   VPC2   VPC3
```
### Benefits
- Centralized routing
- Supports transitive routing
- Connects VPCs, VPNs, and Direct Connect
- Simplifies network architecture
****

## 14. AWS PrivateLink
    Used when one AWS application/service needs to expose a service privately to another AWS account or VPC.
****
## 15. VPN (Virtual Private Network)
    VPN creates an encrypted tunnel between an on-premises network and AWS using the Internet.
    On-Prem Data Center
         |
       VPN
         |
      AWS VPC
### Characteristics
- Encrypted
- Quick setup
- Low cost
- Internet dependent
- Variable latency
****

## 16. AWS Direct Connect
    Direct Connect provides a dedicated private physical connection between your data center and AWS.
```
Data Center
     |
Direct Connect
     |
AWS
```
### Characteristics
- Dedicated private network
- Predictable latency
- High bandwidth
- Bypasses public Internet
****

## 17. VPC Flow Logs

    VPC Flow Logs record metadata about network traffic entering and leaving AWS resources.
#### Captured Information
- Source IP
- Destination IP
- Source Port
- Destination Port
- Protocol
- ACCEPT/REJECT status
****

## 18. NAT Gateway
    
    A NAT Gateway (Network Address Translation Gateway) is a managed AWS service that lets resources in a private subnet connect to the internet or other AWS services, while keeping them hidden from incoming internet traffic.
    How It Works
    1. Private subnet resources send traffic to the NAT Gateway.
    2. NAT Gateway translates their private IPs into its own public IP.
    3. Traffic goes out to the internet.
****
    Stateful      = Remembers connection (Security Group)
    Stateless     = Doesn't remember connection (NACL)
    Ingress       = Incoming traffic
    Egress        = Outgoing traffic
    Ephemeral Port = Temporary client port (e.g. 55000)
    Overlapping CIDR = Two networks using same IP range
    Routing Precedence = Most specific route wins
    DNS Support   = Converts hostname to IP
    DNS Hostnames = AWS assigns DNS names to instances
****
![image](https://github.com/iam-veeramalla/aws-devops-zero-to-hero/assets/43399466/89d8316e-7b70-4821-a6bf-67d1dcc4d2fb)
