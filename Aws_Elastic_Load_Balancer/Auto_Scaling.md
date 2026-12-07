## 1. Auto Scaling Group (ASG)
Automatically adds or removes EC2 instances based on load.
```
Users ↑
   |
ASG launches more EC2s
```
```
Users ↓
   |
ASG removes EC2s
```
### Desired / Min / Max Capacity
```
Min = 2
Desired = 4
Max = 10
```
### Health Checks
ASG continuously checks instance health.
```
EC2-1 Healthy ✅
EC2-2 Failed ❌`
```
ASG automatically terminates EC2-2 and launches a replacement.
✅ Self-healing mechanism.

### Target Tracking Scaling
Simplest scaling policy.
```
Keep CPU around 50%
```
If CPU becomes:
```
70%
```
ASG adds instances.

### Step Scaling
Different actions for different load levels, Scale based on severity.
```
CPU > 60%  -> Add 1 Instance
CPU > 80%  -> Add 3 Instances
CPU > 90%  -> Add 5 Instances
```
### Quick Revision
```
Launch Template   = EC2 blueprint
ASG               = Auto add/remove EC2s
Min Capacity      = Lowest allowed instance count
Desired Capacity  = Target instance count
Max Capacity      = Highest allowed instance count
Health Check      = Detect and replace failed EC2s
Target Tracking   = Maintain CPU at target (%)
Step Scaling      = Different scaling for different loads
Simple Scaling    = Fixed scaling action
Scheduled Scaling = Scale at specific times
```

