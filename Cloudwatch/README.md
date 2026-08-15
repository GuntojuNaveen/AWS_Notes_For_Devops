# 📊 AWS CloudWatch Notes

## 🎯 Overview
cloudwatch is basically a gatekeeper for my aws account which will help in understanding and implementing the **monitoring,Alerting,Reporting and logging**
using this features of cloudwatch we can keep track of activities that are happening on our aws account.

---

## 🧩 Fundamentals of CloudWatch

### 🔹 Monitoring
CloudWatch collects and tracks metrics, logs, and events to provide visibility into AWS resources and applications.

---

### 📈 Metrics
- **Definition:** Metrics are time-ordered numerical data points representing resource performance.

- **Examples:**
  - EC2 CPU Utilization
  - Network In/Out
  - RDS Database Connections
  - Lambda Errors and Duration

**Metric Structure:**
- **Namespace** → Category of metrics (e.g., `AWS/EC2`)  
- **Metric Name** → `CPUUtilization`, `RequestCount`  
- **Dimensions** → Filters (e.g., `InstanceId`, `FunctionName`)  
- **Timestamp** → When the metric was recorded  
- **Value** → Actual measurement  

---

### 🚨 Alarms
Alarms monitor metrics and perform actions when thresholds are reached.

**Example:**  
Trigger alarm if **CPU utilization > 80% for 5 minutes**.

**Actions:**
- Send notifications via **SNS**  
- Trigger **Auto Scaling**  
- Invoke **Lambda functions**  
- Create incidents/OpsItems  

**Alarm States:**
- ✅ **OK** → Normal condition  
- ⚠️ **ALARM** → Threshold breached  
- ❓ **INSUFFICIENT_DATA** → Not enough data available  

---

### 📜 Log Insights
Query and analyze logs using CloudWatch Logs Insights.

**Example Query:**
```sql
fields @timestamp, @message
| filter @message like /ERROR/
| sort @timestamp desc
```
### Use Cases:
- Error analysis
- Troubleshooting
- Performance diagnostics

### 🛠️  Custom Metrics
Custom metrics are user‑defined metrics published to CloudWatch using the PutMetricData API.

### Examples:
- Number of orders processed
- Active users
- Application response time
- Payment failures
- Memory utilization
- Disk usage percentage
- Queue length

### Why Use Custom Metrics?
- AWS provides built‑in metrics (e.g., CPUUtilization, NetworkIn, NetworkOut)
- But does not automatically provide:
- Application‑specific KPIs
- Business metrics
- Certain OS‑level metrics (memory, disk) without CloudWatch Agent

### Publishing Custom Metrics:
```bash
aws cloudwatch put-metric-data \
--namespace "MyApplication" \
--metric-name "OrdersProcessed" \
--value 100
```
### Python (boto3):
```bash
import boto3
cloudwatch = boto3.client('cloudwatch')
cloudwatch.put_metric_data(
    Namespace='MyApplication',
    MetricData=[
        {
            'MetricName': 'OrdersProcessed',
            'Value': 100,
            'Unit': 'Count'
        }
    ]
)
```

### ⚖️ CloudWatch for Auto Scaling
CloudWatch metrics can trigger scaling actions automatically.

### Example:
#### Scale Out:  
CPU Utilization > 80% for 5 minutes → Launch new EC2 instance

#### Scale In:  
CPU Utilization < 20% for 15 minutes → Terminate extra instance

### Common Scaling Metrics:
- CPUUtilization
- RequestCount (ALB)
- NetworkIn/NetworkOut
- Memory Utilization (custom)
- Queue Length (SQS)
- Business metrics

### 💰 CloudWatch for Cost Optimization
CloudWatch helps identify underutilized resources.

### Examples:

### Over‑provisioned EC2 (CPU Utilization = 5% for weeks)
→ Move from t3.large to t3.medium  
→ Stop unused instances
→ Schedule shutdown during non‑business hours

### Unused Resources:
- Idle EC2 instances
- Underutilized RDS databases
- Low‑traffic load balancers
- Excess Lambda concurrency

### Billing & Cost Alarms:
- Monitor AWS billing metrics
- Notify when spending exceeds threshold

### Example:  
Monthly AWS Cost > $500 → Trigger SNS notification

----
![cloud-watch-image](../images/cloudwatch.png)

![cloud-watch-image](../images/cpu_screen.png)

![cloud-watch-image](../images/alaram_screen.png)
