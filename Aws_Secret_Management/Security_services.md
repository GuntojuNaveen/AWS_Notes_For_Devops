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
