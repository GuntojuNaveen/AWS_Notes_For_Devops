# AWS Cloud Cost Optimization - Identifying Stale Resources

## Identifying Stale EBS Snapshots

In this example, we'll create a Lambda function that identifies EBS snapshots that are no longer associated with any active EC2 instance and deletes them to save on storage costs.

### Description:

The Lambda function fetches all EBS snapshots owned by the same account ('self') and also retrieves a list of active EC2 instances (running and stopped). For each snapshot, it checks if the associated volume (if exists) is not associated with any active instance. If it finds a stale snapshot, it deletes it, effectively optimizing storage costs.

## Demo: Cost Optimization with AWS Snapshots

- Create an EC2 instance and take a snapshot of its attached volume.

  ![EC2 Snapshot Demo](../images/snapshot1.png)
  
- Deploy a Lambda function:
- Create a new AWS Lambda function.
- Paste the ebs_stale_snapshots.py script into the function.
- Deploy it and test using a sample event.
- Increase the timeout to 10 seconds in the Lambda configuration tab.
- At this stage, errors will occur because the Lambda execution role does not yet have permissions to describe snapshots.

  ![EC2 Snapshot Demo](../images/snapshot2.png)

## Add IAM permissions:
- In the Lambda permissions section, locate the IAM role.
- Attach policies that allow DescribeSnapshots and DeleteSnapshots.
- Run the test again. You will now see an UnauthorizedOperation error when calling the DescribeInstances operation.

  ![EC2 Snapshot Demo](../images/snapshot3.png)

## Update EC2 role permissions:
- Attach DescribeVolumes and DescribeInstances permissions to the EC2 role created earlier.
- Run the test again. It will succeed, but the snapshot will not be deleted because the volume is still attached to the EC2 instance.

- Delete the EC2 instance:
- Terminating the instance also removes the associated volume.
- Run the test again. This time, the snapshot will be deleted successfully.

   ![EC2 Snapshot Demo](../images/snapshot4.png)
****
## Alternative scenario:
- Create a standalone volume and take a snapshot of it.
- Run the test. Since the volume is not attached to any EC2 instance, the snapshot will be deleted.

## Automating with EventBridge:
- So far, the Lambda function has been triggered manually.
- To make it event‑driven, go to Amazon EventBridge.
- Create a scheduler event according to your requirements to automatically trigger the Lambda function.


