# AWS KMS

## 1. KMS (Key Management Service)
- AWS service used to create and manage encryption keys.
- Used to encrypt and decrypt data.
- Integrated with services like S3, EBS, RDS and Secrets Manager.

## 2. KMS Key Policy
- Resource-based policy attached to a KMS key.
- Controls who can use or manage the key.
- Defines permissions such as:
  - kms:Encrypt
  - kms:Decrypt
  - kms:GenerateDataKey
  - kms:DescribeKey

## 3. KMS Grants
- Grants provide specific KMS permissions to a principal.
- Commonly used by AWS services to access KMS keys.
- Can be created and revoked independently of the key policy.

## 4. Envelope Encryption
- Used to encrypt large amounts of data securely.
- A data key encrypts the actual data.
- KMS key encrypts the data key.
- Encrypted data and encrypted data key are stored together.
- The plaintext data key is not stored.

## 5. Key Rotation
- Rotation changes the cryptographic key material.
- Old key material is retained so existing encrypted data can still be decrypted.
- Automatic rotation is available for supported KMS keys.
- Customer-managed keys can also be rotated manually.

# AWS Secrets Manager

## 6. Secrets Manager
- Stores sensitive information such as:
  - Database passwords
  - API keys
  - Application credentials
- Encrypts secrets using AWS KMS.
- Supports automatic secret rotation when configured.
- Applications can retrieve secrets using AWS SDK or API.

## 7. Secure Secret Retrieval
- Never hardcode passwords or access keys in application code.
- Assign an IAM role to EC2, Lambda or other supported workloads.
- Give the role minimum required permissions.
- Retrieve secrets using Secrets Manager API.
- Avoid printing secrets in application logs.

# AWS Systems Manager Parameter Store

## 8. Parameter Store
- Stores application configuration and parameters.
- Supports three parameter types:
  - String – normal text.
  - StringList – comma-separated values.
  - SecureString – encrypted sensitive values.
- SecureString uses AWS KMS for encryption.
- Supports IAM-based access control.

## 9. Secrets Manager vs Parameter Store

| Feature | Secrets Manager | Parameter Store |
|---|---|---|
| Main purpose | Store secrets | Store configuration and secrets |
| Encryption | KMS | KMS for SecureString |
| Automatic rotation | Supported | Not built-in |
| Cost | Generally higher | Standard parameters have no additional charge |
| Use case | DB passwords, API keys | Application configuration, parameters |

# Encryption

## 10. Encryption at Rest
- Protects data stored on disks or storage services.
- Examples:
  - S3 bucket encryption
  - EBS volume encryption
  - RDS encryption
- Commonly uses AWS KMS.

## 11. Encryption in Transit
- Protects data while moving across networks.
- Uses TLS/HTTPS.
- Configure HTTPS on ALB and applications.
- Use TLS for database connections where supported.
