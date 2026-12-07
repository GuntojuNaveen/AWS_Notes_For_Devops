# AWS Storage Concepts

## 1. EBS (Elastic Block Store)
EBS is a virtual hard disk attached to an EC2 instance.
```
EC2
 |
EBS Volume
```
## 2. EBS Volume Types
Different workloads need different disks.
```
gp3 = General Purpose
io2 = High IOPS Database(oracle)
st1 = High Throughput (Bigdata)
sc1 = Cheap Archive HDD
```
## 3. EBS Snapshots
A Snapshot is a backup of an EBS volume.
```
EBS Volume
     |
 Snapshot
     |
Amazon S3
```
AWS stores snapshots internally in S3.

## 4. EBS Encryption
Protects stored data. here AWS uses KMS

## 5. Instance Store
Temporary storage physically attached to host machine. it is very fast storage. here the problem is if instance stops data lost.
```
EC2
 |
Instance Store
```

