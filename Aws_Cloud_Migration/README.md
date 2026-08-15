# AWS Cloud Migration - Strategy, Tools and the Complete Process

AWS cloud migration is the process of moving applications, databases and infrastructure from your current environment (on-premise, colocation, another cloud provider, PaaS) to Amazon Web Services.
The scope depends on your starting point and goals:
****
## The 7R migration strategies
- AWS defines seven migration strategies (the “7Rs”) that determine how each workload moves to the cloud.
- Choosing the right strategy per application is the single biggest decision affecting project cost, timeline and outcome.

### 1. Rehost (lift-and-shift)
- Moving applications 1:1 to EC2 or containers without code changes.
- The fastest approach: typical rehost migrations complete in days to weeks per application.
- You get cloud benefits (elasticity, pay-as-you-go) immediately but don’t optimise for cloud-native patterns.
- Good for applications with a 1-2 year remaining lifespan or when speed matters more than optimisation.
- AWS Application Migration Service (MGN) automates rehost by continuously replicating servers to AWS and orchestrating cutover with minimal downtime.

### 2. Replatform
- Migrating with targeted adaptations to managed services.
- Examples: replacing self-hosted PostgreSQL with RDS, swapping cron jobs for EventBridge + Lambda, moving from self-managed Redis to ElastiCache.
- You keep the application architecture but offload operational burden.
- Replatforming typically adds 2-4 weeks per workload compared to rehost, but reduces ongoing maintenance costs by 40-60%.
- For most mid-complexity applications, this is the sweet spot between effort and benefit.

### 3. Refactor / Re-architect
- Rebuilding applications for cloud-native patterns: microservices, containers (ECS/EKS), serverless (Lambda), event-driven architecture (EventBridge, SQS, SNS).
- The most expensive and time-consuming approach, but delivers the best long-term results: independent deployments, horizontal scaling, reduced blast radius.
- Reserve re-architecting for core business applications where you need capabilities that the current architecture can’t deliver: true horizontal scaling, multi-region deployment, or zero-downtime deployments.

### 4. Relocate
- Moving infrastructure at the hypervisor level - primarily relevant for VMware workloads moving to VMware Cloud on AWS.
- The application, OS and configuration remain identical. Useful when you need to vacate a data centre quickly without touching application stacks.

### 5. Retain
- Not everything should move right now. Workloads with complex dependencies, regulatory constraints or upcoming end-of-life can stay on-premise temporarily.
- Retain isn’t “never migrate” - it’s “not in this wave.” You document these workloads and plan a future migration path.

### 6. Retire
- Some workloads don’t need to migrate at all. During assessment, you’ll often discover applications that are redundant, unused or can be replaced by a SaaS product.
- Retiring them before migration reduces scope and cost. In our experience, 10-20% of workloads in a typical enterprise portfolio fall into this category.

### 7. Repurchase
- Replacing custom-built software with a commercial SaaS product.
- Example: migrating a self-hosted CRM to Salesforce, or replacing a custom monitoring stack with Datadog.
- The application doesn’t move to AWS - it moves to a vendor.
- Include repurchase in your migration strategy for workloads where building in-house no longer makes business sense.
****
### How to choose
- In practice, most migration projects combine 3-4 strategies. A typical distribution for a 20-application portfolio:
- Retire: 3-4 applications
- Retain: 2-3 applications (migrate in next wave)
- Rehost: 5-7 applications (internal tools, legacy apps)
- Replatform: 5-8 applications (the majority)
- Refactor: 2-3 applications (core products)
- Repurchase: 1-2 applications
We determine the strategy per workload during the assessment phase based on business value, technical complexity, team capacity and timeline constraints.
****
### AWS migration tools
- AWS provides a suite of migration services that handle different aspects of the process.
- Knowing which tools exist helps you understand what’s automated vs. what requires custom engineering.

1. AWS Migration Hub
2. AWS Application Migration Service (MGN)
3. AWS Database Migration Service (DMS)
4. AWS Schema Conversion Tool (SCT)
5. AWS Transfer Family

### Choosing the right tool combination

Scenario	Tools
- Server rehost (lift-and-shift)	MGN + Migration Hub
- Database migration (same engine)	DMS
- Database migration (different engine)	SCT + DMS
- VMware workloads	VMware Cloud on AWS or MGN
- Large-scale data transfer (TB+)	AWS DataSync or Snowball Edge
- File transfer workflows	AWS Transfer Family
- For most mid-scale migrations (5-20 applications), the combination of MGN (for servers) + DMS (for databases) + Migration Hub (for tracking) covers 80% of needs.
- The remaining 20% is custom automation built with Terraform and CI/CD pipelines.
****
### The AWS migration process step by step

#### 1. Current environment assessment
- We start with an audit. We map all applications, databases, integrations, dependencies and data flows.
- We identify stateful and stateless components.
- We document compliance requirements and SLAs.
- The output: a dependency map, migration approach recommendation (lift-and-shift vs re-platform vs re-architect) for each workload, and an initial cost model.
- This is the go/no-go decision point. This phase typically takes 3-5 days.

#### 2. Proof of Concept and architecture selection
- For the key workload we build a prototype on AWS.
- We verify performance, costs and integrations in a controlled environment.
- We design the target architecture following the AWS Well-Architected Framework.
- The PoC eliminates the biggest risk: discovering during production migration that the chosen architecture doesn't meet requirements.
- It takes 1-2 weeks and gives you real numbers instead of estimates.

#### 3. Infrastructure as Code
- We define all infrastructure in code using OpenTofu, Terraform or Terragrunt for environments isolated with AWS accounts (multi-account).
- VPC, subnets, security groups, ECS/EKS clusters, RDS databases, IAM policies - everything is defined in code, version-controlled in Git and reproducible.
- This is the foundation the remaining phases build on.
- Without IaC, every infrastructure change carries the risk of configuration drift and lacks auditability.
- We also build CI/CD pipelines (GitHub Actions, GitLab CI) for automated infrastructure deployment.

#### 4. Phased migration
- We migrate environment by environment: dev first, then staging, then production.
- Each phase has a defined rollback plan.
- For databases we choose the strategy based on SLA requirements: a maintenance window with pg_dump/restore, or continuous replication via AWS DMS with minimal downtime.
- The phased approach catches problems before they reach end users.
- We've seen teams attempt big-bang migrations.
- Problems that take hours to resolve in a phased approach can stretch into weeks in that scenario.

#### 5. Validation and cutover
- After migrating to staging we run performance tests, data integrity validation and application integration tests.
- Only after positive verification do we switch DNS in production.
- We keep the old environment as a rollback option for 1-2 weeks.

#### 6. Post-migration support
- The first weeks after cutover are a stabilisation period.
- We monitor performance metrics, optimise costs (right-sizing based on real workload), deploy alerts and runbooks.
- We transfer knowledge to the team and document the architecture.
- Optionally we offer an ongoing support retainer for infrastructure maintenance and development, but the goal is always to hand control to your team with the right tools and documentation.
****
### Common AWS cloud migration mistakes
After delivering dozens of migration projects, these are the patterns that consistently cause timeline overruns, budget surprises or post-migration instability.
1. Skipping assessment phase
- Leads to hidden dependencies and migration failures.
2. Ignoring data transfer costs.
- Causes unexpected and often large billing surprises. 
3. Treating cloud like a data center (oversized EC2, no scaling).
- Results in oversized EC2 instances and wasted spend.  
4. Attempting big‑bang migration.
- Attempting to migrate everything at once over a single weekend. When something goes wrong (and it always does), the blast radius is your entire stack.
5. Neglecting security from the start
- Creates vulnerabilities that are costly to fix later.







