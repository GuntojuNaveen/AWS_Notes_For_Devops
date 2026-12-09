
# Amazon DynamoDB

## 1. What is DynamoDB?

- Amazon DynamoDB is a fully managed NoSQL database service provided by AWS.
- It stores data in key-value and document formats.
- It does not require managing database servers.
- AWS automatically manages infrastructure, scaling, availability, and maintenance.
- It provides single-digit millisecond performance for many workloads.
- It is suitable for applications that require fast and scalable database access.

### Real-time Example

Consider an e-commerce application.

DynamoDB can store:
- User details
- Shopping cart information
- Product information
- Order details
- User session information

---

## 2. DynamoDB Architecture

DynamoDB stores data in tables.

Important components:

### Table
- A table is a collection of data.
- Similar to a table in a relational database.
- Example: `Users`, `Orders`, `Products`.

### Item
- An item is an individual record in a table.
- Similar to a row in an SQL database.

### Attribute
- An attribute is a field inside an item.
- Similar to a column in an SQL database.
- Different items can have different attributes.

### Example

Users table:

| UserID | Name | Location |
|---|---|---|
| 101 | Naveen | Hyderabad |
| 102 | Rahul | Mumbai |
| 103 | Kiran | Bangalore |

- Table: Users
- Item: One user record
- Attributes: UserID, Name, Location

---

## 3. Primary Keys in DynamoDB

A primary key uniquely identifies every item in a table.

DynamoDB supports two types of primary keys.

### A. Partition Key (Simple Primary Key)

- Contains only one attribute.
- DynamoDB uses its value to determine the partition where the item is stored.
- Every item must have a unique partition key.

Example:

| UserID | Name |
|---|---|
| 101 | Naveen |
| 102 | Rahul |
| 103 | Kiran |

Here, `UserID` is the partition key.

### B. Composite Primary Key

- Contains two attributes:
  - Partition Key
  - Sort Key
- Multiple items can have the same partition key.
- The combination of partition key and sort key must be unique.

Example:

| UserID | OrderID | Product |
|---|---|---|
| 101 | ORD01 | Laptop |
| 101 | ORD02 | Mobile |
| 102 | ORD03 | Keyboard |

Here:
- Partition Key: UserID
- Sort Key: OrderID

A user can have multiple orders.

---

## 4. DynamoDB Indexes

Indexes allow us to query data using attributes other than the table's primary key.

DynamoDB supports two important secondary indexes.

### A. Global Secondary Index (GSI)

- Allows querying using a different partition key.
- Can also have a different sort key.
- Can be created during or after table creation.
- Has its own read and write capacity settings when using provisioned capacity.
- Useful when applications need multiple query patterns.

Example:

Main table:
- Partition Key: UserID
- Sort Key: OrderID

GSI:
- Partition Key: Product
- Sort Key: OrderDate

Now we can query orders using Product instead of UserID.

### B. Local Secondary Index (LSI)

- Uses the same partition key as the main table.
- Uses a different sort key.
- Must be created during table creation.
- Supports alternative sorting and querying within the same partition key.

Example:

Main table:
- Partition Key: UserID
- Sort Key: OrderID

LSI:
- Partition Key: UserID
- Sort Key: OrderDate

Now we can query a user's orders based on order date.

### GSI vs LSI

| Feature | GSI | LSI |
|---|---|---|
| Partition Key | Different | Same as table |
| Sort Key | Different or optional | Different |
| Creation | During or after table creation | Only during table creation |
| Query | Different partition key | Same partition key |
| Capacity | Separate capacity in provisioned mode | Uses table capacity in provisioned mode |

---

## 5. DynamoDB Capacity Modes

Capacity mode determines how DynamoDB handles read and write requests.

There are two modes.

### A. On-Demand Capacity Mode

- No need to configure read and write capacity.
- DynamoDB automatically handles traffic.
- You pay based on the number of read and write requests.
- Suitable for unpredictable workloads.
- Useful for applications with variable traffic.

Example:
- An application receives 100 requests in one minute.
- The next minute it receives 10,000 requests.
- On-demand mode automatically handles changing traffic within its scaling behavior.

### B. Provisioned Capacity Mode

- We configure read and write capacity.
- Read Capacity Units (RCU) control read throughput.
- Write Capacity Units (WCU) control write throughput.
- Suitable for predictable workloads.
- Auto Scaling can automatically adjust provisioned capacity based on utilization.

### On-Demand vs Provisioned

| Feature | On-Demand | Provisioned |
|---|---|---|
| Capacity Configuration | Not required | Required |
| Scaling | Automatic | Manual or Auto Scaling |
| Traffic | Unpredictable | Predictable |
| Billing | Per request | Configured capacity |
| Use Case | Variable workloads | Stable workloads |

---

## 6. DynamoDB Read and Write Capacity

### Read Capacity Unit (RCU)

- Determines the read throughput available in provisioned mode.
- Strongly consistent reads consume more capacity than eventually consistent reads.
- Eventually consistent reads generally consume half the capacity of strongly consistent reads for the same item size.

### Write Capacity Unit (WCU)

- Determines the write throughput available in provisioned mode.
- One WCU supports one write per second for an item up to 1 KB.

Important:
- Item size affects capacity consumption.
- Large items consume more capacity.
- Requests exceeding available provisioned capacity may be throttled.

---

## 7. DynamoDB Backup and Recovery

DynamoDB provides backup and recovery options.

### A. On-Demand Backup

- Allows us to create a manual backup of a table.
- Useful before application changes or migrations.
- Backups are retained until deleted.
- Backup and restore operations do not consume table read/write capacity.

### B. Point-in-Time Recovery (PITR)

- Allows restoring a table to a specific point in time.
- Helps recover from accidental data deletion or incorrect updates.
- Supports recovery within the previous 35 days.
- Recovery creates a new table; it does not overwrite the existing table.

Example:
- A developer accidentally deletes important records.
- PITR can restore the table to a point before the deletion.

---

## 8. DynamoDB Security

### IAM Permissions
- IAM policies control who can access DynamoDB.
- We can allow or deny operations such as:
  - dynamodb:GetItem
  - dynamodb:PutItem
  - dynamodb:DeleteItem
  - dynamodb:Query
  - dynamodb:Scan

### Encryption
- DynamoDB encrypts data at rest by default.
- AWS KMS manages encryption keys.
- Applications communicate with DynamoDB through HTTPS.

### VPC Endpoints
- DynamoDB supports Gateway VPC Endpoints.
- EC2 instances in private subnets can access DynamoDB without using a NAT Gateway or Internet Gateway.

---

# Amazon ElastiCache

## 9. What is Amazon ElastiCache?

- Amazon ElastiCache is a fully managed in-memory caching service.
- It stores frequently accessed data in memory.
- It reduces repeated database queries.
- It improves application response time.
- It reduces the load on databases.

### Real-time Example

Consider an e-commerce application.

- Thousands of users frequently access product details.
- Instead of querying DynamoDB or RDS every time, the application stores frequently requested product details in ElastiCache.
- Subsequent requests retrieve the data from cache.
- This improves response time and reduces database load.

---

## 10. ElastiCache Engines

ElastiCache supports these engines:

### A. Redis OSS / Valkey

- Supports advanced data structures.
- Supports features such as replication and persistence, depending on configuration.
- Supports high availability through replication and Multi-AZ options.
- Suitable for caching, session storage, leaderboards, and real-time applications.

### B. Memcached

- Simple in-memory caching engine.
- Supports distributed caching across multiple nodes.
- Suitable for simple key-value caching.
- Does not provide Redis-style persistence or replication.

### Redis OSS / Valkey vs Memcached

| Feature | Redis OSS / Valkey | Memcached |
|---|---|---|
| Data Structures | Advanced | Simple key-value |
| Persistence | Supported | Not supported |
| Replication | Supported | Not supported |
| Use Case | Advanced caching | Simple caching |
| High Availability | Supported | Requires application-level handling |

---

## 11. How ElastiCache Works

ElastiCache commonly follows the cache-aside pattern.

Steps:

1. User sends a request to the application.
2. Application checks ElastiCache.
3. If data exists, it returns data from the cache.
4. This is called a Cache Hit.
5. If data does not exist, it is called a Cache Miss.
6. Application fetches data from the database.
7. Application stores the result in ElastiCache.
8. Future requests can retrieve it from the cache.

### Cache Hit
- Requested data is available in cache.
- Application returns data directly from ElastiCache.
- Faster response.

### Cache Miss
- Requested data is not available in cache.
- Application fetches data from the database.
- Application may store the result in cache for future requests.

---

## 12. Cache Expiration (TTL)

- TTL means Time To Live.
- It defines how long cached data remains valid.
- After expiration, the cached item is no longer available.
- The application can fetch fresh data from the database.

Example:
- Product details are cached for 10 minutes.
- After 10 minutes, the cached entry expires.
- The next request fetches fresh data from the database.

---

## 13. ElastiCache High Availability

### Replication
- Redis OSS / Valkey supports primary and replica nodes.
- Replicas can serve read traffic.
- Replication helps maintain additional copies of data.

### Multi-AZ
- Redis OSS / Valkey can use Multi-AZ with automatic failover.
- If the primary node fails, a replica can be promoted.
- This improves availability.

### Backup
- Redis OSS / Valkey supports backup and restore.
- Backup options depend on the engine and configuration.
- Memcached does not provide persistence or backup in the same way.

---

## 14. ElastiCache Security

### VPC
- ElastiCache resources are deployed inside a VPC.
- Applications connect through private network addresses.

### Security Groups
- Control inbound and outbound network traffic.
- Allow application servers to connect to the cache on the required port.

### Encryption
- Encryption at rest is supported by eligible configurations.
- Encryption in transit protects communication between applications and cache nodes.
- Authentication options depend on the engine and configuration.

---

# DynamoDB vs ElastiCache

| Feature | DynamoDB | ElastiCache |
|---|---|---|
| Purpose | NoSQL database | In-memory cache |
| Storage | Persistent database | Primarily memory |
| Data | Main application data | Frequently accessed data |
| Performance | Low latency | Very low latency |
| Durability | Persistent | Cache data may be lost |
| Usage | Store users, orders, products | Cache sessions and product data |

---

# 15. Real-Time Application Architecture

Example: E-commerce application using DynamoDB and ElastiCache.

```text
             Users
               |
               v
        Application / API
               |
               v
         ElastiCache
               |
        +------+------+
        |             |
     Cache Hit     Cache Miss
        |             |
        v             v
    Return Data    DynamoDB
                      |
                      v
                Store in Cache
                      |
                      v
                 Return Data
```

### Production Flow

1. User requests product details.
2. Application checks ElastiCache.
3. If product data exists, return it immediately.
4. If data is missing, query DynamoDB.
5. Store the retrieved data in ElastiCache with a suitable TTL.
6. Return the response to the user.

---

# 16. AWS DevOps Use Cases

### DynamoDB
- Store application configuration.
- Store user sessions and metadata.
- Store application events and records.
- Build serverless applications with AWS Lambda.
- Store deployment-related application state.

### ElastiCache
- Cache frequently accessed API responses.
- Store application sessions.
- Reduce database load.
- Improve application response time.
- Support real-time leaderboards and counters.

---

# 17. Troubleshooting Scenarios

### Scenario 1: DynamoDB Throttling

Problem:
- Application receives throttling errors.

Possible reasons:
- Provisioned capacity is insufficient.
- Traffic is too high.
- Partition key distribution is uneven.

Solutions:
- Review CloudWatch metrics.
- Increase provisioned capacity or enable Auto Scaling.
- Consider on-demand capacity.
- Review partition key design.

### Scenario 2: High Database Load

Problem:
- Application frequently queries DynamoDB for the same data.

Solution:
- Introduce ElastiCache.
- Cache frequently accessed data.
- Configure appropriate TTL.
- Monitor cache hit rate.

### Scenario 3: Stale Cache Data

Problem:
- Application returns outdated product information.

Solutions:
- Configure suitable TTL.
- Invalidate or update cache when database data changes.
- Implement a cache invalidation strategy.

### Scenario 4: ElastiCache Connection Failure

Problem:
- Application cannot connect to ElastiCache.

Check:
- Is the cache available?
- Are application and cache in reachable networks?
- Does the security group allow the required port?
- Are the correct endpoint and port configured?
- Are authentication credentials correct?
---

# 18. Quick Revision

- DynamoDB = Fully managed NoSQL database.
- Table = Collection of items.
- Item = Individual record.
- Attribute = Field in an item.
- Partition Key = Determines item partition placement.
- Sort Key = Organizes related items.
- GSI = Supports queries using a different partition key.
- LSI = Same partition key with a different sort key.
- On-Demand = No capacity configuration required.
- Provisioned = Configure read and write capacity.
- RCU = Read Capacity Unit.
- WCU = Write Capacity Unit.
- PITR = Restore data to a previous point in time.
- ElastiCache = Managed in-memory caching service.
- Cache Hit = Data available in cache.
- Cache Miss = Data unavailable in cache.
- TTL = Cache expiration time.
- Redis OSS / Valkey = Advanced in-memory data store.
- Memcached = Simple distributed caching engine.
