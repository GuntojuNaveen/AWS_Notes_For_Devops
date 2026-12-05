**Cloud Computing** is the delivery of computing services such as servers, storage, databases, networking, software, and analytics over the internet ("the cloud") instead of using your own physical infrastructure
***
### Benefits:- 
 - ✅ Pay as you go
 - ✅ Access from anywhere
 - ✅ High availability
 - ✅ Easy scalability
 - ✅ Reduced maintenance

 ### Types of Cloud Services
 #### 1. IaaS (Infrastructure as a Service)
 
  - You manage the operating system and application while the provider manages the underlying infrastructure.
  - **Example:** EC2 virtual machine, EBS volume, VPC

 #### 2. PaaS (Platform as a Service)
  - Provides a platform to develop and deploy applications
  - **Example:** Elastic Beanstalk; managed application platforms
 #### 3. SaaS (Software as a Service)
  - You use a complete software application rather than managing its infrastructure.
  - **Example:** A hosted business application like Gmail, Microsoft 365
*****
### Public Cloud
A Public Cloud is a cloud environment owned and managed by a third-party cloud provider. Resources are shared among multiple customers, but each customer's data remains isolated and secure.

**Examples:**
- AWS
- Microsoft Azure
- Google Cloud Platform (GCP)

#### Advantages:
- Low cost
- No hardware maintenance
- Highly scalable
- Pay-as-you-go pricing

**Example:** When you launch an EC2 instance in AWS, you are using a public cloud.
*****
### Private Cloud
A Private Cloud is dedicated to a single organization. The infrastructure is used only by that organization and can be hosted:
- In its own data center
- By a third-party provider

**Examples:**
- OpenStack
- VMware vSphere
- Azure Stack

#### Advantages:
- More control
- Better customization
- Enhanced security and compliance
**Example:** A bank running its own cloud infrastructure inside its data center for security reasons is using a private cloud.
  
- A third model you'll often hear about is Hybrid Cloud, which combines both public and private clouds.
- For example, a bank might keep sensitive customer data in a private cloud while hosting its web application on AWS.
*****
### Cloud Computing Concepts
#### 1. Scalability
- Ability of a system to handle increasing workload by adding resources.
**Example:** Add more EC2 instances to support more users.

#### 2. Elasticity
- Ability of a system to automatically scale resources up or down based on demand.
**Example:** Auto Scaling adds instances during peak traffic and removes them when traffic decreases.

####  3. Availability
- Ability of a system to remain operational and accessible with minimal downtime.
**Example:** Deploying applications across multiple Availability Zones (AZs).

#### 4. Fault Tolerance
- Ability of a system to continue operating even when a component fails.
**Example:** Traffic is redirected to healthy EC2 instances if one instance fails.
****
AWS Global Infrastructure consists of Regions, Availability Zones, Data Centers, and Edge Locations distributed worldwide. It enables customers to build scalable, highly available, fault-tolerant, and low-latency applications.

**Multi-AZ** design deploys resources across multiple Availability Zones within a single AWS Region to achieve high availability and fault tolerance.
**Multi-Region** design deploys resources across multiple AWS Regions to provide disaster recovery and business continuity in case an entire Region becomes unavailable.

| Feature | Multi-AZ | Multi-Region |
|---|---|---|
| **Scope** | Within one AWS Region | Across multiple AWS Regions |
| **Protects Against** | Availability Zone or data center failure | Complete AWS Region failure |
| **Cost** | Lower | Higher |
| **Latency** | Low latency within the Region | Helps optimize latency for global users |
| **Use Case** | High Availability (HA) | Disaster Recovery (DR) |
******

## AWS Endpoints and ARNs

### 1. AWS Endpoints

An **AWS Endpoint** is a URL or network address used to communicate with an AWS service.

**Examples:**

| AWS Service | Endpoint |
|---|---|
| S3 | `https://s3.ap-south-1.amazonaws.com` |
| EC2 | `https://ec2.ap-south-1.amazonaws.com` |
| IAM | `https://iam.amazonaws.com` |
| STS | `https://sts.ap-south-1.amazonaws.com` |

**Types of Endpoints:**
- **Public Endpoint:** Access AWS services through public service endpoints.
- **Interface VPC Endpoint:** Privately access supported AWS services using private IP addresses.
- **Gateway VPC Endpoint:** Privately access S3 and DynamoDB through VPC route tables.

### 2. AWS ARNs (Amazon Resource Names)

An **ARN** is a unique identifier used to identify AWS resources.

**ARN Format:**

```text
arn:partition:service:region:account-id:resource
```

**Examples:**

| Resource | ARN |
|---|---|
| S3 Bucket | `arn:aws:s3:::my-bucket` |
| S3 Object | `arn:aws:s3:::my-bucket/app.zip` |
| EC2 Instance | `arn:aws:ec2:ap-south-1:123456789012:instance/i-1234567890abcdef0` |
| IAM User | `arn:aws:iam::123456789012:user/devops-user` |
| IAM Role | `arn:aws:iam::123456789012:role/EC2-S3-Role` |

### 3. Difference Between Endpoint and ARN

| Feature | Endpoint | ARN |
|---|---|---|
| Purpose | Connect to AWS services | Identify AWS resources |
| Format | URL / Network address | Standard ARN format |
| Usage | CLI, SDK, Applications | IAM policies and resource identification |
| Example | `https://s3.ap-south-1.amazonaws.com` | `arn:aws:s3:::my-bucket` |

**Remember:**
- Endpoint = Where you connect to an AWS service.
- ARN = Which AWS resource you identify or control.
*****

## AWS Shared Responsibility Model

The **AWS Shared Responsibility Model** defines security responsibilities between AWS and the customer.

- **AWS:** Security OF the Cloud.
- **Customer:** Security IN the Cloud.

### 1. AWS Responsibilities
- Physical data centers and buildings.
- Physical servers and storage.
- Networking infrastructure.
- Hardware maintenance.
- Hypervisor and virtualization layer.

### 2. Customer Responsibilities
- IAM users, roles and permissions.
- Data encryption and protection.
- EC2 operating system patching.
- Security groups and firewall rules.
- Application security.
- Data backup and recovery.

### 3. Responsibility Based on AWS Services

| AWS Service | AWS Responsibility | Customer Responsibility |
|---|---|---|
| EC2 | Physical servers, networking, hypervisor | OS patching, applications, security groups |
| S3 | Storage infrastructure | Bucket permissions, data protection |
| RDS | Infrastructure and managed database platform | Database access, data and configurations |
| Lambda | Infrastructure and runtime environment | Function code and IAM permissions |
| EKS | Managed control plane | Worker nodes (if customer-managed), containers and RBAC |

### 4. Practical Example

For an EC2 Linux server:

- **AWS:** Maintains physical servers and underlying infrastructure.
- **Customer:** Manages Linux patching, IAM permissions, security groups and application security.

**Remember:**
- AWS = Security OF the Cloud.
- Customer = Security IN the Cloud.
****

## AWS Security Principles

AWS security principles are best practices used to protect AWS resources, applications, infrastructure and data from unauthorized access and security threats.

### 1. Least Privilege Access
- Give users and applications only the permissions they need.
- Avoid unnecessary administrator access.
- Use IAM policies to control permissions.

**Example:** An EC2 instance that only needs to read files from S3 should get `s3:GetObject` permission, not full S3 access.

### 2. Defense in Depth
- Use multiple layers of security.
- Do not depend on a single security mechanism.

**Example:** Use IAM, Security Groups, Network ACLs, encryption and firewalls together.

### 3. Enable MFA
- Enable Multi-Factor Authentication for additional account security.
- Protect AWS root and IAM accounts with MFA.

### 4. Encrypt Data
- Encrypt data at rest and in transit.
- Use AWS KMS to manage encryption keys.

**Example:**
- At rest: Encrypt EBS volumes and S3 objects.
- In transit: Use HTTPS/TLS.

### 5. Monitor and Audit
- Monitor AWS resources and user activities.
- Use CloudTrail to track API activities.
- Use CloudWatch to monitor logs and metrics.
- Use AWS Config to track resource configuration changes.

### 6. Automate Security
- Automate security checks and routine tasks.
- Use AWS Systems Manager for patch management.
- Use security scanning tools in CI/CD pipelines.

### 7. Secure Network Access
- Keep resources in private subnets where public access is not required.
- Allow only required ports through Security Groups.
- Use VPC endpoints for private access to supported AWS services.

### Quick Revision

| Principle | Purpose |
|---|---|
| Least Privilege | Give minimum required permissions |
| Defense in Depth | Use multiple security layers |
| MFA | Add an extra authentication layer |
| Encryption | Protect data |
| Monitoring and Auditing | Track activities and detect issues |
| Automation | Reduce manual security work |
| Network Security | Control network access |

**Remember:** AWS security is about controlling access, protecting data, securing networks, monitoring activities and continuously checking configurations.
*****

## AWS Well-Architected Framework

The **AWS Well-Architected Framework** provides best practices to design and operate secure, reliable, efficient and cost-effective cloud applications.

It consists of **6 Pillars**:

### 1. Operational Excellence
- Focuses on monitoring, automation and continuous improvement.
- **Example:** Use CloudWatch alarms to monitor EC2 CPU utilization.

### 2. Security
- Protects AWS resources, applications and data.
- Follow least privilege access, MFA and encryption.
- **Example:** Use IAM roles to provide EC2 access to S3.

### 3. Reliability
- Ensures applications remain available and recover from failures.
- Use Multi-AZ, backups and Auto Scaling.
- **Example:** Deploy an application across two Availability Zones.

### 4. Performance Efficiency
- Focuses on improving application performance and resource utilization.
- Choose suitable instance types and use caching.
- **Example:** Use CloudFront to deliver content with lower latency.

### 5. Cost Optimization
- Focuses on reducing unnecessary AWS expenses.
- Right-size resources and remove unused services.
- **Example:** Stop unused development EC2 instances.

### 6. Sustainability
- Focuses on reducing resource waste and environmental impact.
- Use resources efficiently and scale based on demand.
- **Example:** Use Auto Scaling to reduce unused computing capacity.

### Quick Revision

| Pillar | Main Focus | Example |
|---|---|---|
| Operational Excellence | Monitoring and automation | CloudWatch |
| Security | Protect resources and data | IAM, KMS |
| Reliability | Availability and recovery | Multi-AZ |
| Performance Efficiency | Application performance | CloudFront |
| Cost Optimization | Reduce expenses | Cost Explorer |
| Sustainability | Reduce resource waste | Auto Scaling |

**Remember:** These six pillars help us build secure, reliable, high-performing and cost-effective AWS applications.
****

## AWS Well-Architected Framework – E-commerce Application Example

Suppose we deploy an E-commerce application on AWS where users can log in, view products and place orders.

### 1. Operational Excellence
- Monitor application and server performance.
- Automate application deployments.
- Configure alerts for failures.
- **Example:** Use CloudWatch to alert when EC2 CPU utilization exceeds 80%.

### 2. Security
- Control access using IAM roles.
- Restrict network access using Security Groups.
- Enable MFA.
- Encrypt application and database data.
- **Example:** Allow only application servers to connect to the RDS database.

### 3. Reliability
- Deploy EC2 instances across multiple Availability Zones.
- Use Load Balancer to distribute traffic.
- Configure Auto Scaling.
- Enable RDS Multi-AZ and backups.
- **Example:** If one EC2 instance fails, traffic is routed to another healthy instance.

### 4. Performance Efficiency
- Improve application response time.
- Use caching for frequently accessed data.
- Choose suitable EC2 instance types.
- Use content delivery networks.
- **Example:** Use CloudFront to deliver product images faster.

### 5. Cost Optimization
- Remove unused AWS resources.
- Choose the right EC2 instance size.
- Stop unused development servers.
- Monitor AWS spending.
- **Example:** Reduce EC2 instances during low application traffic using Auto Scaling.

### 6. Sustainability
- Avoid unnecessary resource usage.
- Scale infrastructure based on demand.
- Remove unused resources.
- Use storage efficiently.
- **Example:** Auto Scaling reduces the number of EC2 instances when application traffic is low.
***********
# AWS Pricing Basics

## 1. AWS Pricing Model
- **Pay-as-you-go:** Pay only for resources you use.
- **Save when you commit:** Get discounts for long-term commitments.
- **Pay less when you use more:** Volume-based discounts.

## 2. Pricing of AWS Services

| Service | Pricing Based On |
|---|---|
| EC2 | Instance running time |
| S3 | Storage used (GB/month) |
| EBS | Storage provisioned |
| RDS | Instance running time + storage |
| Lambda | Requests + execution duration |
| Data Transfer | Data transferred (GB) |

## 3. AWS Purchasing Options
- **On-Demand:** Pay for usage, no long-term commitment.
- **Reserved Instances:** Commit for 1 or 3 years.
- **Savings Plans:** Commit to a consistent hourly spend for 1 or 3 years.
- **Spot Instances:** Use spare AWS capacity at lower prices; can be interrupted.
- **Dedicated Hosts:** Dedicated physical server for your use.

## 4. AWS Cost Management Tools

| Tool | Purpose |
|---|---|
| Pricing Calculator | Estimate AWS costs |
| Cost Explorer | Analyze AWS spending |
| AWS Budgets | Set budgets and cost alerts |
| Cost and Usage Report | Detailed billing information |
| Trusted Advisor | Cost optimization recommendations |

## 5. How to Reduce AWS Costs
- Stop unused EC2 instances.
- Choose the right EC2 instance size (Right-sizing).
- Delete unused EBS volumes and snapshots.
- Use S3 Lifecycle policies.
- Use Savings Plans for predictable workloads.
- Monitor expenses using Cost Explorer and AWS Budgets.

**Remember:** AWS Pricing = Pay for usage + Choose the right pricing option + Monitor costs + Optimize resources.
*****













 
