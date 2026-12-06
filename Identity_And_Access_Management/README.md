# AWS Zero to Hero – Day 2

## 🔐 Identity & Access Management (IAM)

Day 2 focuses on **IAM**, the backbone of security in AWS.  
IAM controls **who can access what** in your AWS account.

---

## 🌟 Key Concepts

# AWS IAM Foundation

## 1. IAM Users
- Represents an individual person or application.
- Can access AWS using a username and password.
- Can have access keys for programmatic access.
- Permissions are assigned using IAM policies.

**Example:** Developer needs access to EC2.

## 2. IAM Groups
- Collection of IAM users.
- Attach policies to a group.
- All users in the group get the group's permissions.

**Example:**
- Group: Developers
- Users: User1, User2, User3
- Policy: EC2 access

All three users get EC2 permissions.

## 3. IAM Roles
- Provides temporary security credentials.
- Used by users, AWS services and trusted external identities.
- No permanent username/password or access keys like IAM users.
- Permissions are assigned using policies.

**Example:**
- EC2 needs access to S3.
- Create an IAM Role.
- Attach an S3 access policy.
- Attach the role to EC2.
- EC2 can access S3 without storing access keys.

## 4. IAM Policies
- Policies define what actions are allowed or denied.
- Written in JSON format.
- Can be attached to IAM users, groups and roles.
- Define which AWS resources can be accessed.
  
  ```
                                                     AWS IAM
                                                        |
                             +-----------------------------------------------------+
                             |                                                      |
                       IAM Identities                                          IAM Policies
                             |                                                      |
                       +--------+-----------+                               +-------+----------------------+
                       |        |           |                               |                              |
                     User     Group        Role                       Identity-Based Policies     Resource-Based Policies            
                                            |                               |
                                     +------+-------+                       +----------------------------+
                                     |              |                       |           |                |
                                Trust Policy  Permissions Policy         AWS Managed  Customer Managed  Inline
                                                                
  ```

**Example:** Allow a user to start EC2 instances.

## 5. Identity-Based vs Resource-Based Policies

| Identity-Based Policy | Resource-Based Policy |
|---|---|
| Attached to IAM users, groups or roles | Attached directly to AWS resources |
| Defines what an identity can do | Defines who can access a resource and what they can do |
| Example: IAM policy | Example: S3 bucket policy |

**Example:**
- Identity-based: Allow a developer to read S3 objects.
- Resource-based: Allow a specific AWS account to access an S3 bucket.

## 6. AWS Managed vs Customer-Managed vs Inline Policies

| Policy Type | Explanation |
|---|---|
| AWS Managed | Created and maintained by AWS |
| Customer-Managed | Created and managed by us |
| Inline | Directly attached to one IAM user, group or role; has a one-to-one relationship |

**Examples:**
- AWS Managed: `AmazonS3ReadOnlyAccess`
- Customer-Managed: Custom policy created for EC2 access.
- Inline: A policy directly attached to one developer user.

## 7. JSON Policy Structure

IAM policies are written in JSON format.

**Example:**

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::my-bucket/*"
    }
  ]
}
```

## 8. Important JSON Policy Elements

| Element | Meaning |
|---|---|
| Version | Policy language version |
| Statement | Contains permission rules |
| Effect | Allow or Deny |
| Action | What action is allowed or denied |
| Resource | Which AWS resource |
| Condition | Optional conditions for permissions |

### Effect
- `Allow` – Allows an action.
- `Deny` – Denies an action.

### Action
- Specifies which AWS operation is allowed or denied.
- Example: `s3:GetObject`, `ec2:StartInstances`.

### Resource
- Specifies which AWS resource the action applies to.
- Example: Specific S3 bucket or EC2 instance ARN.

### Condition
- Adds conditions to allow or deny access.
- Example: Allow access only from a specific IP address.

### Important Difference

| Identity-Based Policy | Resource-Based Policy |
|---|---|
| No `Principal` element | Contains `Principal` element |
| Attached to IAM identity | Attached to AWS resource |
| Defines what identity can do | Defines who can access the resource |

## 9. Principle of Least Privilege
- Give users and services only the minimum permissions required.
- Avoid giving unnecessary permissions.
- Do not provide AdministratorAccess to everyone.
- Review permissions regularly.

**Example:**
- Developer only needs to start and stop EC2.
- Give `ec2:StartInstances` and `ec2:StopInstances` permissions.
- Do not give full EC2 or administrator access.

**Remember:** IAM follows the principle of giving only the permissions required to perform a task.
---

## 🛠️ Best Practices (as emphasized by Abhishek)

1. **Don’t use the root account** for everyday work.  
2. **Enable MFA (Multi‑Factor Authentication)** for root and critical IAM users.  
3. Follow the **principle of least privilege** — give only the permissions needed.  
4. Use **groups** to manage permissions instead of assigning them individually.  
5. Use **roles** for service‑to‑service communication.  

---


---

## ⏭️ Next Steps

Day 3 → Introduction to **EC2 (Elastic Compute Cloud)**.
