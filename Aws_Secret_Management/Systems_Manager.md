
# AWS Systems Manager (SSM)

## 1. What is AWS Systems Manager?

- AWS Systems Manager (SSM) is a service used to centrally manage and operate AWS resources.
- It helps manage EC2 instances and supported on-premises servers.
- It allows administrators to:
  - Connect to servers without SSH.
  - Execute commands remotely.
  - Automate operational tasks.
  - Manage software patches.
  - Maintain server configurations.
  - Store configuration parameters and secrets.

## 2. SSM Agent

- SSM Agent is software installed on EC2 instances and supported servers.
- It allows Systems Manager to communicate with and manage those machines.
- It runs in the background on the managed instance.
- Many AWS-provided AMIs already include SSM Agent.

**Requirements:**
- SSM Agent must be installed and running.
- The instance must have an IAM role with required Systems Manager permissions, commonly `AmazonSSMManagedInstanceCore`.
- The instance must have network connectivity to the required Systems Manager endpoints.

## 3. Managed Nodes

- A managed node is a server registered with AWS Systems Manager.
- It can be:
  - EC2 instances.
  - On-premises servers.
  - Supported virtual machines.
- Once registered, you can manage it through Systems Manager.
- You can use Session Manager, Run Command, Patch Manager and other SSM features.

**Example:**
- You have 20 EC2 instances.
- All instances have SSM Agent installed and the required IAM permissions.
- They appear as managed nodes in Systems Manager.
- You can manage them centrally without connecting to each instance individually.

## 4. Session Manager

- Session Manager provides secure access to EC2 instances without SSH or RDP.
- You can open a terminal session directly from the AWS Console or AWS CLI.
- No need to open inbound port 22 for Linux or port 3389 for Windows.
- No need to manage SSH keys.
- Sessions can be logged to CloudWatch Logs or S3 when configured.

**Example:**
- You have a private EC2 instance without a public IP.
- Normally, you might need a bastion host to connect through SSH.
- Using Session Manager, you can connect without a bastion host, provided the required IAM permissions and network connectivity are configured.

## 5. Run Command

- Run Command allows you to execute commands or scripts remotely on managed nodes.
- You do not need to log in to each EC2 instance.
- You can execute commands on one or multiple instances.
- It uses SSM documents to define the commands or actions.

**Example:**
- You have 50 EC2 instances.
- You want to check disk usage on all instances.
- Use Run Command to execute:

```bash
df -h
```

- The command runs on the selected instances.
- You can view the execution status and output in Systems Manager.

**Common use cases:**
- Install software.
- Restart services.
- Check disk usage.
- Execute shell scripts.
- Collect system information.

## 6. State Manager

- State Manager helps maintain the desired configuration of managed nodes.
- It uses associations to define which configuration or command should run and how frequently.
- It can automatically apply configurations on a schedule.

**Example:**
- Your company requires the CloudWatch Agent to be installed on all EC2 instances.
- You create a State Manager association to install or configure the agent.
- Systems Manager applies the configuration to the selected instances according to the association schedule.

**Common use cases:**
- Maintain software installations.
- Ensure required configurations are applied.
- Run scripts periodically.
- Maintain consistent server configurations.

## 7. Patch Manager

- Patch Manager helps automate operating system patching on managed nodes.
- It can scan instances for missing patches and install approved patches.
- It supports supported Linux and Windows operating systems.
- It uses patch baselines to define which patches are approved.
- Patching can be scheduled using Maintenance Windows.

**Example:**
- Your company has 100 EC2 instances.
- You need to install approved security patches every month.
- Configure a patch baseline and use Patch Manager to scan and install patches.
- You can monitor patch compliance through Systems Manager.

**Important terms:**
- **Patch Baseline:** Defines which patches are approved for installation.
- **Patch Group:** Groups instances that use a particular patch baseline.
- **Scan:** Checks which patches are missing.
- **Install:** Installs approved missing patches.

## 8. Automation

- Systems Manager Automation helps automate operational tasks in AWS.
- It uses Automation runbooks to define a sequence of steps.
- It can perform actions on AWS resources and managed nodes.
- It reduces manual work and repetitive operational tasks.

**Example:**
- An EC2 instance is experiencing an issue.
- You can create an Automation runbook to:
  1. Stop the EC2 instance.
  2. Create an EBS snapshot.
  3. Perform the required maintenance.
  4. Start the EC2 instance.

**Common use cases:**
- Create EBS snapshots.
- Restart EC2 instances.
- Automate operational procedures.
- Perform resource maintenance.
- Troubleshoot common issues.

## 9. Maintenance Windows

- Maintenance Windows allow you to schedule operational tasks during specific time periods.
- You can schedule tasks such as:
  - Installing patches.
  - Running scripts.
  - Updating software.
  - Performing maintenance operations.
- You can define the schedule, duration and target managed nodes.
- Maintenance Window tasks can use Run Command, Automation and other supported task types.

**Example:**
- Your production servers should not be patched during business hours.
- Configure a Maintenance Window for Sunday at 2 AM.
- Schedule Patch Manager to install approved patches during that window.

## 10. Parameter Store

- Parameter Store is a capability of AWS Systems Manager.
- It securely stores configuration data and application parameters.
- Applications and scripts can retrieve parameters when required.
- It supports three main parameter types:

| Type | Purpose |
|---|---|
| String | Stores normal text values |
| StringList | Stores comma-separated values |
| SecureString | Stores encrypted values using AWS KMS |

**Example parameters:**

| Parameter Name | Value | Type |
|---|---|---|
| `/dev/db/host` | `dev-db.example.com` | String |
| `/dev/app/port` | `8080` | String |
| `/prod/db/password` | Encrypted database password | SecureString |

**How it works:**
1. Create a parameter in Parameter Store.
2. Store the application configuration or secret.
3. Give the EC2 IAM role permission to read the required parameter.
4. The application retrieves the parameter using AWS SDK or CLI.
5. For SecureString, Systems Manager uses KMS to encrypt and decrypt the value.

**Benefits:**
- Avoid hardcoding configuration values in application code.
- Centralize configuration management.
- Control access using IAM.
- Encrypt sensitive values using KMS.

**Note:** Parameter Store SecureString can store secrets, but AWS Secrets Manager is generally more suitable when you need features such as managed secret rotation.

## 11. Important Differences

| Service | Purpose |
|---|---|
| SSM Agent | Allows a machine to communicate with Systems Manager |
| Managed Nodes | Servers registered with Systems Manager |
| Session Manager | Connect to servers without SSH/RDP |
| Run Command | Execute commands remotely |
| State Manager | Maintain desired server configurations |
| Patch Manager | Scan and install operating system patches |
| Automation | Automate operational tasks using runbooks |
| Maintenance Windows | Schedule maintenance activities |
| Parameter Store | Store configuration values and parameters |

## 12. Real-Time Production Example

**Scenario: A company manages 100 EC2 instances.**

1. Install SSM Agent on all EC2 instances.
2. Attach the required IAM role to each instance.
3. Register the instances as managed nodes.
4. Use Session Manager to connect to private EC2 instances without SSH.
5. Use Run Command to execute scripts across multiple instances.
6. Use State Manager to maintain required software configurations.
7. Use Patch Manager to install approved security patches.
8. Use Maintenance Windows to schedule patching during weekends.
9. Use Automation to perform repetitive operational tasks.
10. Use Parameter Store to store application configuration and encrypted parameters.

## 13. Interview Questions

1. What is AWS Systems Manager?
2. What is the purpose of SSM Agent?
3. What is a managed node?
4. How does Session Manager connect to a private EC2 instance without SSH?
5. What is the difference between Session Manager and Run Command?
6. What is the difference between State Manager and Run Command?
7. What is Patch Manager?
8. What is a patch baseline?
9. What is the purpose of Maintenance Windows?
10. What is an Automation runbook?
11. What is the difference between Parameter Store and Secrets Manager?
12. How can you execute a command on 100 EC2 instances without logging in individually?
13. How can you automate monthly patching of production servers?
14. What IAM permissions are required for an EC2 instance to become a managed node?
15. Can Session Manager work with a private EC2 instance without a public IP?
