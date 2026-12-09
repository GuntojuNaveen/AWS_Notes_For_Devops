# AWS Security Services

## 1. Amazon GuardDuty
- AWS threat detection service.
- Continuously monitors AWS accounts and workloads for suspicious activity.
- Uses machine learning, threat intelligence and anomaly detection.
- Identifies potential security threats.

**Examples:**
- Suspicious API calls.
- Unusual login activity.
- Communication with malicious IP addresses.
- Possible compromised EC2 instances.

**Use:** Detect security threats and generate findings for investigation.

## 2. AWS Security Hub
- Centralized security service that provides visibility into security findings.
- Collects findings from services such as GuardDuty, Inspector and Macie.
- Checks resources against security standards.
- Helps identify security risks across AWS accounts.

**Example:**
- GuardDuty detects suspicious activity.
- Inspector identifies software vulnerabilities.
- Macie detects sensitive data exposure.
- Security Hub provides centralized visibility into these findings.

**Use:** Centralized security monitoring and compliance.

## 3. Amazon Inspector
- Automated vulnerability management service.
- Scans supported workloads for security vulnerabilities.
- Identifies software vulnerabilities and unintended network exposure.

**Supported resources include:**
- EC2 instances.
- Container images in Amazon ECR.
- Lambda functions.

**Example:**
- An EC2 instance has an outdated package with a known vulnerability.
- Inspector identifies the vulnerability and reports its severity.

**Use:** Identify and fix security vulnerabilities.

## 4. AWS WAF (Web Application Firewall)
- Protects web applications from common web attacks.
- Can be associated with supported services such as:
  - Application Load Balancer.
  - Amazon CloudFront.
  - Amazon API Gateway.
- Uses rules to allow, block or monitor web requests.

**Examples:**
- Block SQL injection attempts.
- Block cross-site scripting (XSS) attacks.
- Block requests from specified IP addresses.
- Apply rate-based rules to control excessive requests.

**Use:** Protect web applications from malicious HTTP/HTTPS traffic.

## 5. AWS Shield
- Protects applications against Distributed Denial of Service (DDoS) attacks.
- Helps maintain application availability.

**Types:**

### Shield Standard
- Automatically enabled for AWS customers.
- Provides protection against common network and transport layer DDoS attacks.
- No additional charge.

### Shield Advanced
- Paid protection with additional DDoS detection and mitigation capabilities.
- Provides enhanced visibility and response support.
- Includes additional protections for supported AWS resources.

**Use:** Protect applications from DDoS attacks.

## 6. Amazon Macie
- Data security service used to discover and protect sensitive data in Amazon S3.
- Uses machine learning and pattern matching to identify sensitive information.
- Helps identify publicly accessible or improperly shared sensitive S3 data.

**Examples:**
- Detect personal information.
- Identify credit card numbers.
- Identify sensitive documents stored in S3.
- Find buckets that may expose sensitive data.

**Use:** Discover and protect sensitive data stored in S3.

# Security Best Practices

## 7. Least Privilege Principle
- Give users and applications only the permissions they need.
- Avoid giving unnecessary administrator access.
- Grant access to specific resources and actions.
- Review and remove unused permissions regularly.

**Example:**

A developer needs to upload files to an S3 bucket.

Instead of granting full S3 access, provide only:
- `s3:PutObject`
- Access to the required bucket.

Do not grant unnecessary permissions such as:
- `s3:DeleteBucket`
- `s3:PutBucketPolicy`

**Use:** Reduce security risks caused by excessive permissions.

## 8. AWS Shared Responsibility Model
- AWS and the customer share responsibility for security.
- AWS is responsible for security OF the cloud.
- Customers are responsible for security IN the cloud.

### AWS Responsibility – Security OF the Cloud
AWS manages:
- Physical data centers.
- Physical servers and hardware.
- Networking infrastructure.
- Physical security.
- Underlying infrastructure of AWS services.

### Customer Responsibility – Security IN the Cloud
Customers manage:
- IAM users, roles and permissions.
- Data encryption and protection.
- Network security configurations.
- Operating system patching on EC2.
- Application security.
- Security group and NACL configurations.

### Example: EC2

| AWS Responsibility | Customer Responsibility |
|---|---|
| Physical server security | EC2 operating system security |
| Data center security | OS patching |
| Underlying hardware | Application security |
| Physical networking | Security groups and NACLs |

**Important:**
- Responsibility changes depending on the AWS service.
- For EC2, the customer manages the guest operating system.
- For RDS, AWS manages more of the underlying database infrastructure, while the customer remains responsible for data, access and database configuration.

# Important Differences

## GuardDuty vs Security Hub vs Inspector vs Macie

| Service | Main Purpose |
|---|---|
| GuardDuty | Detect threats and suspicious activity |
| Security Hub | Centralize security findings and security posture |
| Inspector | Find software vulnerabilities |
| Macie | Discover sensitive data in S3 |

## WAF vs Shield

| Feature | AWS WAF | AWS Shield |
|---|---|---|
| Main purpose | Web application protection | DDoS protection |
| Protects against | SQL injection, XSS, unwanted web requests | DDoS attacks |
| Works at | HTTP/HTTPS request level | Network and transport layers, with additional application-layer protections in Shield Advanced |
| Example | Block malicious HTTP requests | Mitigate DDoS attacks |
