# AWS Lambda:-
Till now in all the services we created and managed infrastructure.
here there is one service in AWS where **AWS manages infrastructure for us and we focus only on code**
That service is **AWS Lambda**

In a traditional way developer writes a python application
To run it:-
Create EC2
Install OS
Install Python
Configure Security Groups
Configure Monitoring
Patch Server
Scale Server
Too much operational work.
```bash
Developer --> Write Code --> Manage Server --> Deploy Application
```
## What is AWS Lambda?
AWS Lambda is a serverless compute service that runs code in response to events without requiring users to provision or manage servers.
- You upload code.
- AWS executes the code whenever required.

You don't need:
- EC2
- OS Installation
- Capacity Planning
- Auto Scaling Configuration
- AWS handles everything

here AWS is responsible for:
- Provisioning
- Scaling
- Security
- Availability
- Maintenance

Developers responsibility is to implement the business logic.

## How Lambda Works
Lambda works based on events.
```bash
Event Happens --> Lambda Triggered --> Code Executes --> Output Generated
```
## Common Lambda Triggers

## S3 Trigger
Suppose somebody uploads a file.
```bash
Upload Image --> Amazon S3 --> Lambda Triggered
```
Lambda can:
- Resize image
- Rename image
- Validate image automatically.

## API Gateway Trigger
```bash
User Request --> API Gateway --> Lambda --> Response
```
No EC2 required.
Modern serverless applications use this architecture.

## EventBridge Trigger
Run Lambda every day.
```bash
10 PM Daily --> EventBridge --> Lambda
```
Like Linux cron jobs.

## DynamoDB Trigger
```bash
New Record Added --> DynamoDB --> Lambda
```
Useful for real-time processing.

# Why DevOps Engineers Love Lambda
Because most repetitive activities can be automated.

### Examples:
### Stop Servers at Night (Cost optimization)
```bash
10 PM --> EventBridge --> Lambda --> Stop EC2
```
### Start Servers in Morning(Save money)
```bash
8 AM --> EventBridge --> Lambda --> Start EC2
```
### Backup Automation(Automatic)
```bash
Trigger --> Lambda --> Take Backup
```
## Security Automation
```bash
Security Event --> Lambda --> Remediation
```
DevOps engineers use Lambda heavily for automation.


## Benefits of Lambda
No Server Management
You don't manage:
EC2,OS,Patches
AWS handles it.

## Auto Scaling
```bash
Suppose: 1 Request --> Lambda executes once.
Suppose: 10,000 Requests --> Lambda scales automatically.
No Auto Scaling Group configuration required.
```

## High Availability
```bash
AWS runs Lambda across its managed infrastructure.
Built-in availability.
No additional setup required.
```
## Choose Lambda when:
- Event-driven workloads
- Automation scripts
- APIs
- Background jobs

## Choose EC2 when:
- Long-running applications
- Full OS access needed
- Custom software installation required

## aws lambda use cases:-
1. cost optimization
2. security & compliance:- suppose in your organization there is a restriction that nobody should use gp2 EBS type in your instances.
on the aws account there is a lambda function that will check daily 10AM in the morning anyone created gp2 based EBS volumes in the account. if anyone did it will send the alert on the mail/slack.

whenever we created lambda function it will create automatically a role.
Whenever you hear automation, event-driven architecture, or serverless computing in AWS, the first service that should come to your mind is AWS Lambda.
