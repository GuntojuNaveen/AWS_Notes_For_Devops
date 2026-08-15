# Secret Management on AWS

### Why Do We Need Secret Management?

Suppose your application needs:
- Database Password
- API Keys
- GitHub Token
- JWT Secrets
- AWS Access Keys

### Bad Practice:
```
db_password = "admin123"
```

### If code is pushed to GitHub:
```
GitHub --> Password Exposed --> Security Risk
```
This is why secrets should never be stored in source code

*****
### What is a Secret?
A secret is sensitive information used by applications.

### Examples:
- Passwords
- API keys
- Access tokens
- Database credentials
- Certificates

### Problem Without Secret Management:-
```
Application --> Hardcoded Password
```
### Issues:
- Security Risk
- Password leakage
- Difficult rotation
- Audit problems

## AWS Solutions for Secret Management

AWS mainly provides:
1. AWS Secrets Manager
2. AWS Systems Manager Parameter Store

Both can securely store secrets.
*****
1. ## AWS Secrets Manager:-

Secrets Manager is a service used to securely store and retrieve secrets.
### Examples:
- Database Password
- API Token
- Application Secrets

### Features:-
- Secure Storage
- Secrets are encrypted before storage.
```
Secret --> Encryption --> Secrets Manager
```
### Automatic Rotation:-
- Most important feature.
- Instead of manually changing passwords:
```
Old Password --> Automatic Rotation --> New Password
```
AWS can periodically rotate passwords automatically.

### Fine-Grained Access:-
#### Using IAM:
```
Developer A --> Allowed
Developer B --> Denied
```
Access can be controlled securely.

## Parameter Store:-
It is a Part of AWS Systems Manager.
#### Stores:
- Configuration values
- Secrets
- Environment variables

### Example
Instead of:
```
db_password="admin123"
```
### Store:
```
/db/prod/password
```
inside Parameter Store, Application retrieves it at runtime.

Code should contain business logic, not passwords. Store secrets in AWS Secrets Manager and let applications fetch them securely at runtime.
******
## Parameter Store vs Secrets Manager

| Feature                | Parameter Store | Secrets Manager |
|-------------------------|-----------------|-----------------|
| Store Configurations    | Yes             | Yes             |
| Store Passwords         | Yes             | Yes             |
| Encryption              | Yes             | Yes             |
| Automatic Rotation      | No              | Yes             |
| Cost                    | Lower           | Higher          |
| Recommended for Secrets | Limited         | Best Option     |
******
### Benefits of Secret Management:-
- Better Security
- No Hardcoded Passwords
- Centralized Storage
- Easier Auditing
- IAM-Based Access Control
- Automatic Secret Rotation
- Compliance Friendly
