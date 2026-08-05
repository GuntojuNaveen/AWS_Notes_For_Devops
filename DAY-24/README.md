# Terraform with AWS Project:-

## Why Terraform?

Before Terraform:
```
AWS Console
    ↓  
Create VPC
Create Subnet
Create EC2
Create ALB
```
### Problems:
- Manual work
- Human errors
- Difficult to reproduce
- Slow deployments

Terraform solves this by allowing infrastructure creation using code.
*********
## What is Terraform?

Terraform is an Infrastructure as Code (IaC) tool developed by HashiCorp.
Terraform is an Infrastructure as Code tool used to provision and manage cloud infrastructure through configuration files.
Using Terraform, we can create:
- VPC
- EC2
- S3
- IAM
- Load Balancers
- EKS Clusters
through code.

## AWS Architecture Diagram
```
VPC
 |
 +-- Public Subnet 1
 |      |
 |     EC2
 |
 +-- Public Subnet 2
        |
       EC2

Internet Gateway
      |
Route Table
      |
Application Load Balancer
      |
Target Group
      |
EC2 Instances
```
******
## Terraform Workflow:-
```
Write Code
     |
terraform init
     |
terraform plan
     |
terraform apply
     |
AWS Resources Created
```
********
1. ### terraform init
Initializes Terraform.
```
terraform init
```
### Purpose:
Downloads provider plugins
Initializes working directory

2. ### terraform plan
Shows what Terraform will create.
```
terraform plan
```
### Example:
+ Create VPC
+ Create Subnets
+ Create EC2
No resources are created yet.

3. ### terraform apply
Creates resources.
```
terraform apply
```
Terraform talks to AWS API and provisions infrastructure.

4. ### terraform destroy
Deletes infrastructure.
```
terraform destroy
```
Useful for avoiding AWS charges.
*******
### Important Terraform Files

### provider.tf
Defines cloud provider.
```
provider "aws" {
 region = "ap-south-1"
}
```

### Purpose:-
```
Terraform -> AWS Connection
```
### variables.tf

Stores reusable variables.

```hcl
variable "instance_type" {
 default = "t2.micro"
}
```
*******
### Benefits:
- Reusability
- Flexibility
- Easy maintenance

### main.tf:-
Contains resource definitions.
### Examples:

```
resource "aws_vpc" "main" {}
resource "aws_instance" "web" {}
```
This is the main infrastructure file.

### Components Used in Project:-

#### VPC:-
Provides isolated networking environment.
```
VPC --> Applications Run Here
```
#### Public Subnets:-
Created in multiple Availability Zones.

#### Benefits:
- High Availability
- Fault Tolerance

#### Internet Gateway:-
Allows internet access.
```
Internet --> Internet Gateway --> VPC
```
#### Route Table:-
Controls network routing.
#### Example:
```
0.0.0.0/0 --> Internet Gateway
```
#### EC2 Instances:-
Application servers for hosting web applications.
```
EC2-1
EC2-2
```
#### User Data Scripts:- 
Executed when EC2 starts.
#### Uses:
- Install Apache/Nginx
- Deploy application
- Configure server
```
Launch EC2 --> Run UserData Script --> Application Ready
```
#### Application Load Balancer (ALB):-
Distributes traffic across EC2 instances.
```
Users
  |
 ALB
 / \
EC2 EC2
```
#### Benefits:
- High Availability
- Load Distribution
- Better Performance

#### Target Group:-
Contains backend servers.
```
Target Group
    |
 EC2-1
 EC2-2
```
ALB forwards requests to targets.

#### Health Checks:-
ALB checks:
Is Server Healthy?

If unhealthy:
Traffic Not Sent
This improves reliability.
*****
### Real-Time Flow:-
```
User
 |
ALB
 |
Target Group
 |
EC2 Instances
 |
Application
```
Infrastructure created automatically through Terraform

## Benefits of Terraform:- 
- Infrastructure as Code
- Reusable
- Version Controlled
- Faster Deployments
- Easy Automation
- Consistent Infrastructure
- Multi-Cloud Support

## Difference Between terraform plan and apply?

| Command | Purpose |
|----------|----------|
| `terraform plan` | Shows the execution plan and previews the changes Terraform will make. |
| `terraform apply` | Creates, updates, or deletes infrastructure based on the Terraform configuration. |
**************
![image](terraform_image.png)
