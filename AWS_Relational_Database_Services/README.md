# AWS RDS – Complete Notes

## 1. What is Amazon RDS?

- RDS stands for **Relational Database Service**.
- It is a managed database service provided by AWS.
- We can create and manage relational databases without manually managing database servers.
- AWS takes care of:
  - Database backups.
  - Software patching.
  - Database maintenance.
  - Infrastructure management.
  - Monitoring.
- Our application connects to the RDS database to store and retrieve data.

**Example:**

- We have an application running on EC2.
- Instead of installing MySQL on EC2, we create an RDS MySQL database.
- The application connects to RDS using its endpoint.

**Architecture:**

```text
Users
  |
  v
Application (EC2)
  |
  v
Amazon RDS (MySQL)
  |
  v
Database
```

---

## 2. RDS Database Engines

A database engine is the database software that RDS uses to store and manage data.

AWS RDS supports the following engines:

| Engine | Usage |
|---|---|
| MySQL | Web applications |
| PostgreSQL | Enterprise applications |
| MariaDB | Alternative to MySQL |
| Oracle | Enterprise applications |
| SQL Server | Microsoft-based applications |
| Amazon Aurora | AWS high-performance database |

**Example:**

- If our application uses MySQL, we select MySQL while creating RDS.
- If our application requires PostgreSQL, we select PostgreSQL.

**Remember:**

- Engine = Database type.

---

## 3. DB Subnet Groups

- A DB Subnet Group is a collection of subnets in which AWS can place an RDS database.
- We create a DB Subnet Group inside a VPC.
- It normally contains subnets from at least two different Availability Zones.
- It helps RDS select where to place the database.
- It is important for Multi-AZ deployments.

**Example:**

Suppose we have a VPC with two private subnets.

- Private Subnet 1 → AZ-1
- Private Subnet 2 → AZ-2

We add both subnets to the DB Subnet Group.

RDS can use these subnets to place database resources.

**Remember:**

- DB Subnet Group = Where the database can live.

---

## 4. Parameter Groups

- Parameter Groups contain database configuration settings.
- We use them to customize database engine behaviour.
- Instead of configuring every database parameter individually, we attach a Parameter Group to RDS.

**Examples of parameters:**

- `max_connections` – Maximum database connections.
- `slow_query_log` – Enables slow query logging where supported.
- `connect_timeout` – Connection timeout setting.

**Example:**

Suppose our application has many users.

- The default database configuration allows a certain number of connections.
- We want to customize the maximum connections.
- We modify the appropriate parameter in a Parameter Group.
- We attach that Parameter Group to RDS.

**Remember:**

- Parameter Group = Database settings.

---

## 5. Option Groups

- Option Groups enable additional database features.
- These options depend on the database engine.
- We attach an Option Group to an RDS database when we need supported additional functionality.

**Example:**

- Oracle databases may require additional options such as Oracle features.
- We configure the required option in an Option Group.
- We attach the Option Group to the RDS instance.

**Remember:**

- Option Group = Extra database features.

**Parameter Group vs Option Group**

| Parameter Group | Option Group |
|---|---|
| Configures database settings | Enables additional features |
| Controls database behaviour | Adds supported functionality |
| Example: max_connections | Example: Oracle options |

---

## 6. Multi-AZ Deployment

- Multi-AZ stands for Multiple Availability Zones.
- It is used for **High Availability**.
- AWS maintains a primary database and a standby database in another Availability Zone.
- Data is synchronously replicated to the standby.
- If the primary database fails, AWS automatically performs failover.
- The standby becomes the new primary.
- The standby is not used for normal read queries.

**Architecture:**

```text
             Application
                  |
                  v
             Primary DB
                AZ-1
                  |
          Synchronous Replication
                  |
                  v
              Standby DB
                 AZ-2
```

**Real-time Example:**

- Our application is using an RDS MySQL database in AZ-1.
- Suddenly, AZ-1 experiences a failure.
- AWS detects the failure.
- AWS automatically promotes the standby database in AZ-2.
- The application reconnects to the new primary database.

**Advantages:**

- High availability.
- Automatic failover.
- Reduced downtime during infrastructure failures.

**Remember:**

- Multi-AZ = High Availability.
- Standby database = Not used for normal read traffic.

---

## 7. Read Replicas

- Read Replicas are used to improve database read performance.
- AWS creates a copy of the primary database.
- Data is replicated asynchronously from the primary to the replica.
- Applications can send read queries to the replica.
- Write operations normally happen on the primary database.

**Architecture:**

```text
                 Application
                      |
               +------+------+
               |             |
               v             v
          Primary DB     Read Replica
          (Read/Write)    (Read)
               |
               |
        Asynchronous Replication
```

**Real-time Example:**

Suppose an e-commerce application has:

- 10,000 users viewing products.
- Many users searching for products.
- A smaller number of users placing orders.

We can:

- Send product read queries to Read Replicas.
- Send order write operations to the primary database.
- Reduce the read workload on the primary database.

**Advantages:**

- Improves read performance.
- Reduces read workload on the primary.
- Supports read scaling.

**Remember:**

- Read Replica = Read Scaling.

---

## 8. Multi-AZ vs Read Replica

| Feature | Multi-AZ | Read Replica |
|---|---|---|
| Purpose | High Availability | Read Scaling |
| Replication | Synchronous (standard Multi-AZ standby) | Asynchronous |
| Read Queries | Standby not available for normal reads | Supported |
| Failover | Automatic failover | Promotion can be performed |
| Main Use | Disaster/failure protection within deployment | Reduce read workload |

**Interview Point:**

- Multi-AZ is mainly used for availability.
- Read Replicas are mainly used for read performance.

---

## 9. Automated Backups

- Automated Backups are managed by AWS.
- AWS automatically backs up the database.
- They are used to recover the database.
- They support Point-In-Time Recovery (PITR).
- Retention period can be configured from 0 to 35 days.

**Example:**

Suppose:

- Automated backup retention = 7 days.
- Our database was working correctly yesterday.
- Today, someone accidentally deletes important records.
- We can restore the database to a previous point within the backup retention period.

**Remember:**

- Automated Backup = AWS-managed backup.
- Used for Point-In-Time Recovery.

---

## 10. Manual Snapshots

- A Snapshot is a manual backup of an RDS database.
- We create it whenever we need.
- Snapshots are retained until we manually delete them.
- They are useful before major database changes or upgrades.

**Example:**

Suppose we are planning to upgrade our production RDS database.

Before upgrading:

1. Open AWS RDS.
2. Select the database.
3. Choose Actions.
4. Select Take Snapshot.
5. Enter a snapshot name.
6. Create the snapshot.
7. Proceed with the upgrade.

If something goes wrong, we can restore the database from the snapshot.

**Remember:**

- Snapshot = Manual backup.
- Useful before upgrades and major changes.

---

## 11. Automated Backups vs Snapshots

| Feature | Automated Backup | Manual Snapshot |
|---|---|---|
| Creation | Automatic | Manual |
| Managed by | AWS | User initiates |
| Retention | 0–35 days | Until manually deleted |
| PITR | Supported | Not directly supported |
| Usage | Regular recovery | Before upgrades or important changes |

---

## 12. Point-In-Time Recovery (PITR)

- PITR stands for Point-In-Time Recovery.
- It allows us to restore a database to a specific point in time.
- It uses automated backups and transaction logs.
- We can restore the database to a point within the configured backup retention period.
- RDS creates a new database instance during restoration.

**Example:**

Suppose:

- Database was working correctly at 10:00 AM.
- At 10:30 AM, someone accidentally deleted customer records.
- We identify that the deletion happened at 10:30 AM.
- We can restore the database to 10:25 AM.

**Steps:**

1. Open Amazon RDS.
2. Select the database.
3. Choose Actions.
4. Select Restore to Point in Time.
5. Select the required date and time.
6. Enter a new DB instance identifier.
7. Start the restoration.
8. Verify the restored database.

**Remember:**

- PITR = Restore database to a specific time.
- It creates a new database instance.

---

## 13. Maintenance Windows

- A Maintenance Window is a scheduled time during which AWS can perform database maintenance.
- AWS uses this window for activities such as:
  - Database engine patching.
  - Operating system maintenance.
  - Scheduled updates.
- We can select a preferred maintenance window.
- Some maintenance activities may cause downtime or a brief interruption.

**Example:**

Suppose our application has very low traffic between 2 AM and 3 AM.

We can select this period as the preferred maintenance window.

AWS can perform eligible maintenance during this window.

**Remember:**

- Maintenance Window = Scheduled database maintenance.

---

## 14. RDS Encryption

Encryption protects database information from unauthorized access.

RDS supports two important types of encryption.

### A. Encryption at Rest

- Protects data stored in the database.
- AWS KMS is used for encryption key management.
- We enable encryption while creating the RDS database.
- It protects database storage, backups and snapshots.

**Example:**

Suppose our database contains customer details.

If the underlying storage is accessed without authorization, the stored data remains encrypted.

**Remember:**

- Encryption at Rest = Protects stored data.
- AWS KMS = Key management.

### B. Encryption in Transit

- Protects data while travelling between the application and database.
- SSL/TLS is used to encrypt the connection.
- We configure the database and application to use secure connections.
- The application connects using TLS-enabled database connections.

**Example:**

```text
Application (EC2)
       |
       | HTTPS/TLS encrypted connection
       |
       v
    Amazon RDS
```

**Remember:**

- Encryption in Transit = Protects data during communication.
- SSL/TLS = Secure connection.

---

## 15. Performance Insights

- Performance Insights helps us understand database performance.
- It provides information about database load.
- It helps identify queries that consume more database resources.
- It displays information such as:
  - Database load.
  - Top SQL queries.
  - CPU usage.
  - Wait events.

**Example:**

Suppose our application is responding slowly.

We check Performance Insights.

We identify:

- One SQL query is consuming high database resources.
- Database load is high.
- The query is taking more time to execute.

We can investigate and optimize that SQL query.

**Remember:**

- Performance Insights = Database performance and query analysis.

---

## 16. RDS Upgrade Process

Before upgrading a production RDS database, follow these steps:

1. Take a manual snapshot of the database.
2. Check application compatibility with the new database version.
3. Test the upgrade in a non-production environment.
4. Modify the RDS database.
5. Select the required database engine version.
6. Start the upgrade.
7. Wait until the upgrade is completed.
8. Validate database connectivity.
9. Test application functionality.

**Remember:**

- Always take a snapshot before a major upgrade.
- Test compatibility before upgrading production.

---

## 17. Connecting EC2 to RDS

Suppose:

- Application is running on EC2.
- Database is running on RDS MySQL.

We need to allow EC2 to communicate with RDS.

**Steps:**

1. Create an EC2 instance.
2. Create an RDS MySQL database.
3. Place both resources in the appropriate VPC networking configuration.
4. Open the RDS Security Group.
5. Add an inbound rule:
   - Type: MySQL/Aurora
   - Port: 3306
   - Source: EC2 Security Group.
6. Install a MySQL client on EC2 if required.
7. Connect using the RDS endpoint.

**Architecture:**

```text
EC2 Instance
     |
     | Port 3306
     |
     v
RDS Security Group
     |
     v
RDS MySQL Database
```

**Important:**

- Do not allow MySQL port 3306 from anywhere (0.0.0.0/0).
- Allow access only from the required application Security Group.

---

## 18. Connecting Lambda to RDS

- AWS Lambda can connect to RDS.
- We configure Lambda to access the appropriate VPC and subnets.
- We configure Security Groups to allow database communication.
- We can use AWS Secrets Manager to securely manage database credentials.

**Example:**

```text
User Request
     |
     v
AWS Lambda
     |
     | Port 3306
     |
     v
Amazon RDS MySQL
```

**Remember:**

- Lambda executes application logic.
- RDS stores relational data.

---
![img](/RDS_image.png)

# Important Things to Remember

1. Multi-AZ is mainly for High Availability.
2. Read Replicas are mainly for Read Scaling.
3. Multi-AZ standby is not used for normal read queries.
4. Automated Backups support PITR.
5. Manual Snapshots are retained until deleted.
6. DB Subnet Group defines where RDS can be placed.
7. Security Group controls database access.
8. Parameter Group controls database settings.
9. Option Group enables additional database features.
10. Always take a snapshot before a major production upgrade.
11. Use KMS for encryption at rest.
12. Use SSL/TLS for encryption in transit.
