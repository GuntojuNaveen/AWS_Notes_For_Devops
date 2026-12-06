# AWS IAM – Advanced Concepts

## 1. AWS STS (Security Token Service)
- STS provides temporary security credentials.
- Credentials include Access Key ID, Secret Access Key and Session Token.
- Credentials have an expiry time.
- Commonly used with IAM Roles.

**Example:** EC2 uses an IAM Role to access S3 without storing permanent access keys.

## 2. AssumeRole
- AssumeRole is an AWS STS API operation.
- Allows an identity to temporarily use an IAM Role.
- Trust Policy decides who can assume the role.
- STS provides temporary credentials.

**Example:** EC2 assumes an IAM Role to upload files to S3.

## 3. Temporary Credentials
- Short-term credentials provided by AWS STS.
- Include Access Key ID, Secret Access Key and Session Token.
- Have an expiry time.
- AWS SDKs and supported credential providers can automatically refresh them.

**Example:** EC2 receives temporary credentials through its attached IAM Role.

## 4. Role Chaining
- Assuming one IAM Role using credentials from another assumed IAM Role.
- Used when accessing multiple AWS accounts or roles.
- Maximum session duration for role chaining is 1 hour.

**Example:**

```text
IAM User
    |
    v
Role A
    |
    v
Role B
    |
    v
Access AWS Resources
```

## 5. Cross-Account Access
- Allows one AWS account to access resources in another AWS account.
- Commonly implemented using IAM Roles.
- Target account creates a role with a Trust Policy.
- Source account is allowed to assume that role.
- Permissions Policy defines what resources can be accessed.

**Example:**

```text
AWS Account A          AWS Account B
   Developer  ------>  IAM Role
                           |
                           v
                      S3 Permissions
                           |
                           v
                       S3 Bucket
```

## 6. Service Roles
- IAM Roles used by AWS services.
- Allow AWS services to access other AWS resources.
- Permissions are controlled using IAM policies.

**Examples:**
- EC2 accessing S3.
- Lambda accessing DynamoDB.
- ECS accessing other AWS services.

## 7. EC2 Instance Profiles
- An instance profile is a container for an IAM Role.
- Used to attach an IAM Role to an EC2 instance.
- EC2 uses the role to get temporary credentials.
- Credentials are available through EC2 Instance Metadata Service (IMDS).

**Example:**

```text
EC2 Instance
     |
     v
Instance Profile
     |
     v
IAM Role
     |
     v
S3 Permissions
```

## 8. MFA (Multi-Factor Authentication)
- Adds an extra security verification during login.
- Requires an additional factor besides a password.
- Can use an authenticator app or security key.
- Protects AWS accounts from unauthorized access.
- Can also be required when assuming specific IAM Roles.

**Example:** Login using a password and verify using an MFA code.

## 9. Permission Boundaries
- Defines the maximum permissions an IAM user or role can have.
- Does not directly grant permissions.
- Even if an IAM policy allows an action, the permission boundary must also allow it.

**Example:**
- IAM Policy allows EC2 and S3 access.
- Permission Boundary allows only EC2 access.
- Final access: EC2 only.

**Remember:** Permission Boundary = Maximum permission limit.

## 10. Session Policies
- Used to restrict permissions during a particular role session.
- Passed when assuming an IAM Role.
- Do not grant additional permissions.
- Effective permissions are the intersection of role permissions and session policy.

**Example:**
- IAM Role allows access to all S3 buckets.
- Session Policy allows access only to bucket-A.
- During that session, access is restricted to bucket-A.

**Remember:** Session Policy = Temporary restriction on role permissions.

## 11. IAM Access Analyzer
- Identifies resources shared with external entities.
- Helps identify unintended external access.
- Helps validate IAM policies.
- Can generate IAM policies based on CloudTrail activity.

**Example:** Identifies an S3 bucket that is accidentally shared with another AWS account.

## 12. Identity Federation
- Allows users to access AWS using existing external identity providers.
- Avoids creating separate IAM users for every external user.
- Users authenticate through an Identity Provider (IdP).
- AWS provides temporary credentials to access AWS resources.

**Examples of Identity Providers:**
- Google
- Microsoft Entra ID
- Okta
- Corporate Active Directory

**Example:**

```text
Employee
   |
   v
Google / Microsoft Login
   |
   v
Identity Provider (IdP)
   |
   v
AWS Authentication
   |
   v
Temporary Credentials
   |
   v
AWS Resources
```

**Remember:** Identity Federation = Use an existing identity provider to access AWS.
*********
# AWS IAM Access Advisor

- IAM Access Advisor helps identify which AWS services an IAM user or role has accessed.
- Shows last accessed information for AWS services.
- Helps identify unused permissions.
- Helps implement the **Principle of Least Privilege**.
- Available through the IAM console.

## Example

Suppose a developer has permissions for:
- EC2
- S3
- RDS
- Lambda

But the developer uses only EC2 and S3.

- IAM Access Advisor helps identify that RDS and Lambda permissions have not been used.
- We can review and remove unnecessary permissions.

## IAM Access Advisor vs IAM Access Analyzer

| IAM Access Advisor | IAM Access Analyzer |
|---|---|
| Shows service access history | Identifies resource access and sharing |
| Helps identify unused permissions | Helps identify unintended external access |
| Supports least privilege | Supports access security |
| Shows last accessed information | Analyzes policies and resource access |

## Remember
- **Access Advisor:** Which AWS services are being used?
- **Access Analyzer:** Who can access my AWS resources, and is access unintended?

## 13. Quick Interview Revision

| Concept | Simple Meaning |
|---|---|
| STS | Provides temporary credentials |
| AssumeRole | Allows an identity to use an IAM Role |
| Temporary Credentials | Short-term AWS credentials |
| Role Chaining | Assuming one role using another assumed role |
| Cross-Account Access | Access resources in another AWS account |
| Service Roles | Allow AWS services to access other resources |
| EC2 Instance Profile | Connects an IAM Role to EC2 |
| MFA | Additional authentication security |
| Permission Boundary | Maximum permissions an identity can have |
| Session Policy | Restricts permissions for a particular session |
| IAM Access Analyzer | Identifies and analyzes external access |
| Identity Federation | Access AWS using an external identity provider |

