
# AWS CloudTrail

## 1. CloudTrail
- AWS service used to record and track API activity in an AWS account.
- Helps identify who performed an action, what action was performed, and when.
- Used for auditing, security monitoring and troubleshooting.
- Example: Identify who deleted an EC2 instance or modified an IAM policy.

## 2. Management Events
- Record management operations performed on AWS resources.
- Examples:
  - Creating an EC2 instance.
  - Deleting an S3 bucket.
  - Creating an IAM user.
  - Modifying security groups.
- Management events are available in CloudTrail Event History by default.

## 3. Data Events
- Record operations performed on or within resources.
- Examples:
  - S3 object uploads and downloads.
  - Lambda function invocations.
  - DynamoDB item-level operations.
- Must be explicitly configured for supported resources.
- Can generate high event volumes and additional charges.

## 4. CloudTrail Event History
- Provides the last 90 days of management events in a Region.
- Available automatically without creating a trail.
- Can filter events by:
  - Username
  - Event name
  - Resource name
  - Event source
- Does not provide data events.

## 5. CloudTrail Trail
- A trail records events and delivers them to an S3 bucket.
- Can also send events to CloudWatch Logs.
- Supports management events and configured data events.
- Can be configured for one Region or all Regions.
- Useful for long-term auditing and compliance.

### Event History vs Trail

| Feature | Event History | Trail |
|---|---|---|
| Availability | Automatically available | Must be created |
| Retention | 90 days | Based on S3 retention |
| Management events | Yes | Yes |
| Data events | No | Yes, when configured |
| S3 delivery | No | Yes |
| CloudWatch Logs | No direct delivery | Supported |

# AWS Config

## 6. AWS Config
- AWS service used to track and evaluate AWS resource configurations.
- Maintains configuration history of supported resources.
- Helps identify configuration changes and compliance violations.
- Example: Check whether an S3 bucket has public access enabled.

## 7. Configuration Recorder
- Records configuration changes of supported AWS resources.
- Stores configuration information in AWS Config.
- Must be enabled and configured in the required Region.
- You can select which resource types to record.

## 8. AWS Config Rules
- Rules evaluate whether AWS resources follow required configurations.
- Two types:
  - AWS Managed Rules – predefined by AWS.
  - Custom Rules – created using Lambda or Guard.
- Rule evaluation results:
  - COMPLIANT
  - NON_COMPLIANT
- Examples:
  - Check whether EBS volumes are encrypted.
  - Check whether S3 buckets block public access.
  - Check whether EC2 instances use approved configurations.

## 9. Conformance Packs
- A collection of AWS Config rules and remediation actions.
- Used to evaluate multiple compliance requirements together.
- Can use AWS-provided or custom templates.
- Helps enforce security and compliance standards.
- Example: Deploy a security baseline containing rules for encryption, logging and public access.

# AWS Organizations and SCP

## 10. AWS Organizations
- Service used to centrally manage multiple AWS accounts.
- Helps organize accounts and apply policies.
- Main components:
  - Management Account – creates and manages the organization.
  - Member Accounts – accounts inside the organization.
  - Organizational Units (OUs) – groups of accounts.
  - Service Control Policies (SCPs) – define maximum available permissions.

### Example

Organization
- Production OU
  - Production Account
- Development OU
  - Development Account
- Testing OU
  - Testing Account

## 11. Service Control Policies (SCPs)
- SCPs define the maximum permissions available to accounts in an organization.
- They do not grant permissions.
- Actual access also requires IAM permissions.
- SCPs can be attached to:
  - Organization root
  - Organizational Units (OUs)
  - Individual accounts
- SCPs do not affect the management account.
- SCPs do not restrict service-linked roles.

### Example
- An organization wants to prevent developers from deleting production resources.
- Attach an SCP to the Production OU that denies specific delete actions.
- IAM permissions cannot override an SCP Deny.

### Important SCP Points
- Explicit Deny overrides Allow.
- An action must be allowed by applicable SCPs and IAM policies.
- SCPs restrict permissions; they do not provide access.
- SCPs are useful for enforcing organization-wide security boundaries.

# Important Differences

## CloudTrail vs AWS Config

| Feature | CloudTrail | AWS Config |
|---|---|---|
| Main purpose | Tracks API activity | Tracks resource configuration |
| Answers | Who performed an action? | What is the resource configuration? |
| Tracks | API events | Configuration changes |
| Example | Who deleted an S3 bucket? | Is the S3 bucket publicly accessible? |
| Main use | Auditing and investigation | Compliance and configuration monitoring |

## CloudTrail vs CloudWatch

| Feature | CloudTrail | CloudWatch |
|---|---|---|
| Main purpose | Records AWS API activity | Monitors metrics, logs and alarms |
| Example | Who stopped an EC2 instance? | Is EC2 CPU utilization high? |
| Use case | Auditing | Monitoring and alerting |
