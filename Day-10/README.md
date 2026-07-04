# 📘 AWS API and Its Applications

## 🔹 AWS API Overview
- **AWS API** is the programmatic interface to interact with AWS services.
- All tools like **CLI, Terraform, CloudFormation (CFT), and CDK** ultimately call AWS APIs to provision and manage resources.
- Enables automation, integration, and infrastructure as code (IaC).

---

## 🔹 Applications of AWS API

### 1. **AWS CLI (Command Line Interface)**
- **Definition**: A unified tool to manage AWS services from the terminal.
- **How it works**: Directly invokes AWS APIs using commands.
- **Use cases**:
  - Quick resource creation and management
  - Scripting repetitive tasks
  - Debugging and testing AWS services

**Key Features:**
- Cross-platform (Windows, Linux, macOS)
- Supports profiles for multiple accounts
- Integrates with shell scripting

**Examples:**
```
# List all S3 buckets
aws s3 ls

# Create a new EC2 instance
aws ec2 run-instances --image-id ami-123456 --count 1 --instance-type t2.micro

# Deploy a CloudFormation stack
aws cloudformation create-stack --stack-name MyStack --template-body file://template.yaml
```

## 🔹 Terraform
- Open-source IaC tool using **HCL (HashiCorp Configuration Language)**.  
- Multi-cloud support.  
- Calls AWS APIs via the AWS provider.  
- Best for hybrid/multi-cloud environments.  

---

## 🔹 AWS CloudFormation (CFT)
- AWS-native IaC service.  
- Uses **YAML/JSON templates**.  
- Converts templates into AWS API calls.  
- Best for AWS-only environments with compliance needs.  

---

## 🔹 AWS CDK (Cloud Development Kit)
- Define infrastructure using programming languages (**TypeScript, Python, Java, C#, Go**).  
- Compiles code into CloudFormation templates.  
- Provides reusable **constructs** for AWS services.  
- Best for developers who prefer coding over declarative templates. 
