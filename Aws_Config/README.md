# AWS Config

## First Understand the Problem
Suppose your company says:
All EC2 instances should have monitoring enabled.

Now the company has:
- 100 EC2 Instances
- 50 S3 Buckets
- 20 Security Groups

Will you manually check every resource?
- No.

We need a service that automatically verifies whether resources follow company policies.
That service is **AWS Config**
************
## What is AWS Config?
AWS Config is a service that:

- Continuously monitors AWS resources
- Records configuration changes
- Checks compliance against defined rules
- Shows compliant and non-compliant resources

## Real-Time Example
### Company Rule:
EC2 Monitoring Must Be Enabled

### AWS Config checks:
```
EC2-1 -> Monitoring Enabled
       -> Compliant 

EC2-2 -> Monitoring Disabled
       -> Non-Compliant
``` 
***********
## Important Components:-

### 1. Resource
AWS Resource such as:
- EC2
- S3
- IAM
- Security Groups

### 2. Config Rule
A compliance requirement.
### Example:
```
EC2 Monitoring Enabled
       OR
S3 Bucket Encryption Enabled
```
### 3. Compliance Status
After evaluation:
```
Compliant
or
Non-Compliant
```
***************
## Types of Rules
### Managed Rules:-
Provided by AWS.
### Examples:
```
MFA Enabled
S3 Encryption Enabled
Public Read Access Check
```
### Custom Rules:-
Created by us.
Mostly implemented using Lambda.
### Example:
```
Check if EC2 Monitoring is Enabled
```
*********
## Architecture:-
```
  AWS Resource
      |
  AWS Config
      |
  Config Rule
      |
    Lambda
      |
Compliance Result
```
******
# AWS Config

we'll use AWS Config to detect compliant and non-compliant ec2 instances for below rule.
- compliant ec2 instance has monitoring enabled
- non-compliant ec2 instance does not have monitoring enabled

Step 1: Set Up AWS Config

    Log in to your AWS Management Console.

    Navigate to the AWS Config service.

    Click on "Get started" if you're using AWS Config for the first time.

    Configure the delivery channel settings, which include specifying an Amazon S3 bucket where AWS Config will store configuration history.

    Choose the resource types you want AWS Config to monitor. In this case, select "Amazon EC2 Instances."

Step 2: Create a Custom Config Rule

    Navigate to the AWS Config console.

    In the left navigation pane, click on "Rules."

    Click on the "Add rule" button.

    Choose "Create a custom rule."

    Give your rule a name and description (e.g., "Monitoring for EC2 Instances").

    For "Scope of changes," choose "Resources."

    Define the rule trigger. You can use AWS Lambda as the trigger source. If you haven't already created a Lambda function for this rule, create one that checks whether monitoring is enabled for an EC2 instance. The Lambda function will return whether the resource is compliant or not based on monitoring status.

Step 3: Define the Custom Rule in AWS Config

    Choose your Lambda function from the dropdown list as the evaluator for the rule.

    Specify the trigger type (e.g., "Configuration changes").

    Save the rule.

Step 4: Monitor and Alert

    AWS Config will now continuously evaluate your EC2 instances against the rule you've created.

    If any EC2 instance is found without monitoring enabled, the custom rule's Lambda function will mark it as non-compliant.
*****

![image](aws_config.png)
## AWS Config vs CloudTrail
### AWS Config Tracks:
```
What Changed?
```
### Examples:
- EC2 Type Changed
- Security Group Modified

### CloudTrail Tracks:
```
Who Changed It?
```
### Examples:
- User A Deleted EC2
- User B Created S3 Bucket

**AWS Config continuously checks AWS resources against company policies and tells us whether resources are compliant or non-compliant**
