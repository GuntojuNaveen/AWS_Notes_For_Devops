
# AWS Backup

## 1. What is AWS Backup?

- AWS Backup is a fully managed backup service provided by AWS.
- It helps centrally manage backups across multiple AWS services.
- Instead of configuring backups separately for every service, we can manage them using AWS Backup.
- It automates backup scheduling, retention, and recovery.
- It supports services such as:
  - Amazon EC2
  - Amazon EBS
  - Amazon RDS
  - Amazon DynamoDB
  - Amazon EFS
  - Amazon FSx

### Real-Time Example

Consider a production application running on AWS.

It uses:
- EC2 for application hosting.
- RDS for database storage.
- EBS for EC2 storage.

If the EC2 instance or database fails, we need to recover the data.

Using AWS Backup:
- Automatically create backups.
- Store backups in backup vaults.
- Retain backups for a defined period.
- Restore resources when required.

---

## 2. AWS Backup Architecture

```text
             AWS Backup
                  |
                  v
             Backup Plan
                  |
          +-------+-------+
          |               |
       Schedule        Retention
          |               |
          +-------+-------+
                  |
                  v
             AWS Resources
          +-------+-------+
          |       |       |
         EC2     RDS    DynamoDB
          |       |       |
          +-------+-------+
                  |
                  v
             Backup Vault
                  |
                  v
           Backup Recovery
```

### How It Works

1. Create a backup vault.
2. Create a backup plan.
3. Configure backup frequency.
4. Configure backup retention.
5. Assign AWS resources to the backup plan.
6. AWS Backup automatically creates backups according to the schedule.
7. Backups are stored in the selected backup vault.
8. When required, restore the backup.

---

## 3. What is a Backup Plan?

- A backup plan defines how and when AWS resources should be backed up.
- It contains backup rules.
- Each rule defines the backup schedule, backup vault, and lifecycle settings.
- We can assign multiple resources to one backup plan.

### Important Backup Plan Settings

**1. Backup Frequency**
- Defines how frequently backups are created.
- Examples:
  - Every hour
  - Daily
  - Weekly
  - Monthly

**2. Backup Window**
- Defines when AWS Backup can start the backup job.
- Helps schedule backups during suitable periods.

**3. Backup Vault**
- Defines where the backup recovery points are stored.

**4. Retention Period**
- Defines how long backups should be retained.
- Example: Keep backups for 30 days.

**5. Lifecycle**
- Controls when backups move to a lower-cost storage tier, where supported.
- Can also define when backups are deleted.

### Example

Suppose a company wants to back up its production RDS database.

Backup plan:
- Frequency: Daily
- Backup window: 1 AM
- Backup vault: Production-Vault
- Retention: 30 days

AWS Backup automatically creates and retains backups according to these settings.

---

## 4. What is a Backup Vault?

- A backup vault is a logical container used to store and organize backup recovery points.
- Recovery points are created when AWS resources are backed up.
- We can store backups from multiple AWS resources in a vault.
- We can configure access policies for backup vaults.
- We can use encryption to protect backup data.

### Example

A company can create separate vaults:

| Vault Name | Purpose |
|---|---|
| Dev-Vault | Development backups |
| Test-Vault | Testing backups |
| Production-Vault | Production backups |

### Important Vault Features

**1. Encryption**
- Backup vaults encrypt backup data.
- AWS KMS keys can be used to encrypt backups.
- We can use AWS-managed or customer-managed KMS keys, depending on service support.

**2. Access Policy**
- Controls who can access the backup vault.
- IAM policies and vault access policies help control backup operations.

**3. Backup Protection**
- AWS Backup Vault Lock can help protect backups against deletion or modification of retention settings.
- It supports governance and compliance requirements.

**4. Cross-Region Backup**
- Backups can be copied to another AWS Region when supported and configured.
- Useful for disaster recovery.

**5. Cross-Account Backup**
- Backups can be copied to another AWS account when supported and configured.
- Useful for protecting backups from accidental deletion or compromise in the source account.

---

## 5. What is Backup Retention?

- Retention defines how long backup data should be stored.
- After the retention period, backups can be deleted according to lifecycle settings.
- Retention helps manage storage costs and compliance requirements.

### Example

Suppose a company configures:

- Daily backups.
- Retention: 30 days.

What happens?

- AWS Backup creates a backup every day.
- Each backup is retained for 30 days.
- Older backups expire according to the configured lifecycle.

### Common Retention Examples

| Backup Type | Example Retention |
|---|---|
| Daily | 30 days |
| Weekly | 12 weeks |
| Monthly | 12 months |
| Yearly | 7 years |

*These are example policies. Actual retention depends on business and compliance requirements.*

### Backup Lifecycle

- Move eligible backups to a lower-cost storage tier.
- Delete backups after the configured retention period.
- Lifecycle transitions depend on the AWS service and backup type.

---

## 6. What is Restore?

- Restore means recovering data or resources from a backup.
- If a resource is accidentally deleted or damaged, we can restore it from a recovery point.
- Restore options depend on the AWS service.

### Example: RDS Restore

Suppose:
- An RDS database contains production data.
- A developer accidentally deletes important records.
- We have a backup available.

Recovery process:
1. Open AWS Backup console.
2. Select Backup vaults.
3. Open the required vault.
4. Select the database recovery point.
5. Choose Restore.
6. Configure the restore settings.
7. Start the restore job.
8. Verify the restored database.

Important:
- Restoring an RDS backup generally creates a new DB instance.
- After restoration, verify the data and application connectivity.
- Update application configuration or endpoints if required.

---

## 7. What is Restore Testing?

- Restore testing verifies whether backups can actually be restored.
- Having a successful backup job does not guarantee that recovery will work as expected.
- Restore testing helps identify recovery issues before a real production failure.

### Why is Restore Testing Important?

- Verifies backup integrity.
- Checks whether recovery procedures work.
- Measures recovery time.
- Helps identify missing permissions or configuration.
- Confirms that applications work after restoration.

### Example

A company backs up its production RDS database every day.

However, it never tests restoration.

During a production failure, the team discovers that:
- Required permissions are missing.
- The restored database is not configured correctly.
- The application cannot connect to it.

This can cause longer downtime.

To avoid this, regularly test restoration in a separate test environment.

### Restore Testing Steps

1. Open AWS Backup console.
2. Configure a restore testing plan.
3. Select the supported resource types.
4. Define the restore testing schedule.
5. Configure the testing window.
6. Select the IAM role and required settings.
7. Run the restore test.
8. Verify the restored resource.
9. Check whether the application can access it.
10. Review the restore test results.

### Important Point

- AWS Backup supports automated restore testing for supported resource types.
- Restore testing is different from creating backups.
- Test restored resources in a safe environment to avoid affecting production.

---

## 8. What is RPO (Recovery Point Objective)?

- RPO defines the maximum acceptable amount of data loss measured in time.
- It tells us how much recent data the business can afford to lose.

### Example

Suppose:
- Database backup happens every 24 hours.
- The database fails at 10 PM.
- The latest successful backup was taken at 1 AM.

The business may lose up to 21 hours of data if it restores only from that backup.

Therefore, the recovery point is approximately 21 hours behind the failure.

### Understanding RPO

| RPO | Meaning |
|---|---|
| 24 hours | Business can tolerate up to 24 hours of data loss |
| 1 hour | Business can tolerate up to 1 hour of data loss |
| 5 minutes | Business can tolerate up to 5 minutes of data loss |
| Near zero | Very little data loss is acceptable |

### How to Achieve a Lower RPO?

- Take backups more frequently.
- Enable point-in-time recovery where supported.
- Use database replication.
- Configure cross-Region replication where required.

---

## 9. What is RTO (Recovery Time Objective)?

- RTO defines the maximum acceptable time to restore a service after a failure.
- It tells us how quickly the business needs the application back online.

### Example

Suppose:
- Production application fails at 10 AM.
- Business requires the application to be available again within 2 hours.

Therefore, RTO = 2 hours.

The team must restore the application and its dependencies within that time.

### Understanding RTO

| RTO | Meaning |
|---|---|
| 24 hours | Application can remain unavailable for up to 24 hours |
| 4 hours | Application must recover within 4 hours |
| 1 hour | Application must recover within 1 hour |
| Near zero | Almost continuous availability is required |

### How to Achieve a Lower RTO?

- Automate backup restoration.
- Maintain tested recovery procedures.
- Use Multi-AZ architecture.
- Use cross-Region disaster recovery.
- Maintain standby infrastructure.
- Regularly perform disaster recovery exercises.

---

## 10. Difference Between RPO and RTO

| Feature | RPO | RTO |
|---|---|---|
| Full Form | Recovery Point Objective | Recovery Time Objective |
| Focus | Data loss | Downtime |
| Measures | Time between recoverable data point and failure | Time to restore service |
| Question | How much data can we lose? | How quickly must we recover? |
| Example | Maximum 1 hour of data loss | Recover within 2 hours |

### Easy Way to Remember

- RPO = How much data can we lose?
- RTO = How much time can the application remain down?

---

## 11. Real-Time Production Scenario

### Scenario: E-Commerce Application

An e-commerce company runs its application on AWS.

Infrastructure:
- EC2: Application servers.
- RDS: Customer and order database.
- EBS: Application server storage.
- AWS Backup: Centralized backup management.

Business requirements:
- RPO: 1 hour.
- RTO: 2 hours.

### Backup Configuration

| Resource | Backup Frequency | Retention |
|---|---|---|
| EC2 / EBS | Daily | 30 days |
| RDS | Hourly, if supported by the configured backup method | As per policy |
| DynamoDB | Daily, if required | 30 days |

*The actual schedule must meet the one-hour RPO. For RDS and DynamoDB, consider native point-in-time recovery features where appropriate.*

### Failure Scenario

Suppose the production database becomes corrupted.

Recovery process:

1. Identify the database failure.
2. Select a suitable recovery point.
3. Restore the database.
4. Verify restored data.
5. Update application connectivity if required.
6. Test application functionality.
7. Bring the application back online within the RTO.

---

## 12. AWS Backup vs Native Service Backups

| Feature | AWS Backup | Native Service Backup |
|---|---|---|
| Management | Centralized | Service-specific |
| Scheduling | Backup plans | Service-specific settings |
| Retention | Centralized policies | Service-specific policies |
| Recovery | Centralized console and APIs | Service-specific recovery |
| Use Case | Manage backups across AWS services | Manage backups for an individual service |

Example:
- RDS automated backups can be configured directly in RDS.
- AWS Backup can centrally manage supported RDS backup operations.

---

## 14. Quick Revision

- AWS Backup = Centralized backup management service.
- Backup Plan = Defines when and how resources are backed up.
- Backup Rule = Defines schedule, vault, and lifecycle settings.
- Backup Vault = Stores backup recovery points.
- Recovery Point = A specific backup that can be used for restoration.
- Retention = How long backups are kept.
- Lifecycle = Moves or deletes backups according to configured rules.
- Restore = Recover resources from backups.
- Restore Testing = Verifies that backups can be restored successfully.
- RPO = Maximum acceptable data loss measured in time.
- RTO = Maximum acceptable recovery time.
- Cross-Region Backup = Keeps backup copies in another Region.
- Cross-Account Backup = Keeps backup copies in another AWS account.
- Vault Lock = Helps protect backups against deletion or retention changes.
