
# Hands-on: EC2 Stop Notification Using EventBridge, Lambda and SNS

## Objective
Automatically send an email notification when an EC2 instance is stopped.

## Architecture

EC2 Instance (Stopped)
        |
        v
Amazon EventBridge
        |
        v
AWS Lambda
        |
        v
Amazon SNS
        |
        v
DevOps Team (Email Notification)

## Services Used
- Amazon EC2
- Amazon EventBridge
- AWS Lambda
- Amazon SNS
- AWS IAM
- Amazon CloudWatch Logs

---

## Task 1: Create an EC2 Instance

1. Open AWS Console.
2. Search for EC2.
3. Click **Launch Instance**.
4. Name: `eventbridge-demo`.
5. Select Amazon Linux AMI.
6. Select an eligible instance type, such as `t2.micro` where available.
7. Select or create a key pair if required.
8. Configure a security group. No inbound access is required for this task.
9. Click **Launch Instance**.
10. Wait until the instance state becomes `Running`.
11. Copy the EC2 Instance ID.

## Task 2: Create an SNS Topic

1. Open AWS Console.
2. Search for SNS.
3. Open **Topics**.
4. Click **Create Topic**.
5. Select **Standard**.
6. Topic name: `ec2-stop-notification`.
7. Click **Create Topic**.
8. Open the created topic.
9. Click **Create Subscription**.
10. Protocol: `Email`.
11. Endpoint: Enter your email address.
12. Click **Create Subscription**.
13. Open your email and confirm the subscription.
14. Copy the SNS Topic ARN.

## Task 3: Create a Lambda Execution Role

1. Open IAM.
2. Select **Roles**.
3. Click **Create Role**.
4. Trusted entity: AWS Service.
5. Use case: Lambda.
6. Click Next.
7. Create role name: `lambda-ec2-stop-role`.
8. Create the role.
9. Open the created role.
10. Attach the AWS managed policy:
    - `AWSLambdaBasicExecutionRole`
11. Click **Add Permissions → Create Inline Policy**.
12. Select the JSON editor.
13. Add the following policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "sns:Publish",
      "Resource": "YOUR_SNS_TOPIC_ARN"
    }
  ]
}
```

14. Replace `YOUR_SNS_TOPIC_ARN` with your actual SNS Topic ARN.
15. Policy name: `PublishToEC2StopSNS`.
16. Save the policy.

## Task 4: Create a Lambda Function

1. Open AWS Lambda.
2. Click **Create Function**.
3. Select **Author from scratch**.
4. Function name: `ec2-stop-notifier`.
5. Runtime: Python.
6. Expand **Change Default Execution Role**.
7. Select **Use an existing role**.
8. Choose `lambda-ec2-stop-role`.
9. Click **Create Function**.

### Add Python Code

1. Open the Lambda function.
2. Go to the **Code** tab.
3. Replace the existing code with:

```python
import boto3

sns = boto3.client('sns')

SNS_TOPIC_ARN = 'YOUR_SNS_TOPIC_ARN'

def lambda_handler(event, context):

    instance_id = event['detail']['instance-id']
    state = event['detail']['state']

    message = f"""
    EC2 Instance Alert

    Instance ID: {instance_id}
    Current State: {state}

    Please check the instance.
    """

    sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Subject='EC2 Instance Stopped',
        Message=message
    )

    return {
        'statusCode': 200,
        'body': 'Notification sent successfully'
    }
```

4. Replace `YOUR_SNS_TOPIC_ARN` with your SNS Topic ARN.
5. Click **Deploy**.

## Task 5: Create an EventBridge Rule

1. Open Amazon EventBridge.
2. Select **Rules**.
3. Click **Create Rule**.
4. Rule name: `ec2-stopped-event`.
5. Event bus: `default`.
6. Select **Rule with an event pattern**.
7. Choose AWS events as the event source.
8. Select EC2 as the AWS service.
9. Select **EC2 Instance State-change Notification** as the event type.
10. Configure the state as `stopped`.

Alternatively, use this JSON event pattern:

```json
{
  "source": ["aws.ec2"],
  "detail-type": ["EC2 Instance State-change Notification"],
  "detail": {
    "state": ["stopped"]
  }
}
```

11. Select AWS service as the target type.
12. Select Lambda function as the target.
13. Choose `ec2-stop-notifier`.
14. Create the rule.

EventBridge needs permission to invoke the Lambda function. When selecting the Lambda function as the target through the console, allow the console to configure this permission.

## Task 6: Test the Project

1. Open EC2.
2. Select the `eventbridge-demo` instance.
3. Click **Instance State → Stop Instance**.
4. Wait until the instance state becomes `Stopped`.
5. EventBridge detects the EC2 stopped event.
6. EventBridge invokes the Lambda function.
7. Lambda extracts the EC2 Instance ID and state.
8. Lambda publishes a message to SNS.
9. SNS sends an email notification to the subscribed email address.

### Expected Email

Subject: EC2 Instance Stopped

```text
EC2 Instance Alert

Instance ID: i-xxxxxxxx
Current State: stopped

Please check the instance.
```

## Task 7: Verify Lambda Execution

1. Open AWS Lambda.
2. Select `ec2-stop-notifier`.
3. Open the **Monitor** tab.
4. Click **View CloudWatch Logs**.
5. Open the latest log stream.
6. Verify that the Lambda function executed successfully.

## Expected Result

- EC2 stopped event is detected by EventBridge.
- EventBridge triggers Lambda.
- Lambda executes Python code.
- Lambda publishes a notification to SNS.
- SNS sends an email to the DevOps team.
- Lambda execution logs are available in CloudWatch.

## Cleanup

To avoid unnecessary charges:

1. Terminate the EC2 instance.
2. Delete the EventBridge rule.
3. Delete the Lambda function.
4. Delete the SNS subscription and topic.
5. Delete the IAM role created for this project.

---

## Interview Questions

**1. What is the role of EventBridge in this project?**

EventBridge detects EC2 state-change events and triggers the Lambda function when the instance enters the stopped state.

**2. What does Lambda do?**

Lambda executes Python code, extracts the EC2 Instance ID and publishes a notification to SNS.

**3. Why do we use SNS?**

SNS sends email notifications to subscribed users.

**4. Why does Lambda need an IAM execution role?**

The execution role provides permissions to publish messages to SNS and write logs to CloudWatch.

**5. Can we send an email directly using CloudWatch?**

Yes. CloudWatch Alarms can directly publish notifications to SNS. EventBridge and Lambda are useful when additional event-based processing or automation is required.

**6. What happens if Lambda does not have SNS publish permission?**

Lambda receives an authorization error when it attempts to publish the notification.

**7. Where can we troubleshoot Lambda execution failures?**

Check Lambda execution logs in CloudWatch Logs.

## Important Note

This project sends an email only. It does not automatically restart the EC2 instance.

For automatic restart, you would need to add the `ec2:StartInstances` permission to the Lambda execution role and add the corresponding `start_instances()` operation to the Python code. Automatic restart should only be configured when the business requirement permits it.
