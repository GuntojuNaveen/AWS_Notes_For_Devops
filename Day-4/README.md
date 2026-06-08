# VPC

Imagine you want to set up a private, secure, and isolated area in the cloud where you can run your applications and store your data. This is where a VPC comes into play.

A VPC is a virtual network that you create in the cloud. It allows you to have your own private section of the internet, just like having your own network within a larger network. Within this VPC, you can create and manage various resources, such as servers, databases, and storage.

Think of it as having your own little "internet" within the bigger internet. This virtual network is completely isolated from other users' networks, so your data and applications are secure and protected.

Just like a physical network, a VPC has its own set of rules and configurations. You can define the IP address range for your VPC and create smaller subnetworks within it called subnets. These subnets help you organize your resources and control how they communicate with each other.

To connect your VPC to the internet or other networks, you can set up gateways or routers. These act as entry and exit points for traffic going in and out of your VPC. You can control the flow of traffic and set up security measures to protect your resources from unauthorized access.

With a VPC, you have control over your network environment. You can define access rules, set up firewalls, and configure security groups to regulate who can access your resources and how they can communicate.

![image](https://github.com/iam-veeramalla/aws-devops-zero-to-hero/assets/43399466/12cc10b6-724c-42c9-b07b-d8a7ce124e24)

By default, when you create an AWS account, AWS will create a default VPC for you but this default VPC is just to get started with AWS. You should create VPCs for applications or projects. 

## VPC components 

The following features help you configure a VPC to provide the connectivity that your applications need:

Virtual private clouds (VPC)

    A VPC is a logically isolated virtual network dedicated to your AWS account, the purpose of vpc is to Provide secure, customizable networking for AWS resources like EC2, RDS, and Load Balancers
    
Subnets

    1. A subnet is a smaller section inside a VPC.
    2. It divides the VPC’s IP range into smaller parts.
    3. Each subnet is tied to one Availability Zone.
    
    You usually create:
    4. Public subnet → for resources that need internet access.
    5. Private subnet → for resources that stay internal only.

IP addressing

    1. IP addressing means assigning numbers to devices/resources so they can communicate.
    2. In AWS VPC, you define an IP range (CIDR block) when creating the VPC.
    
    Example: 10.0.0.0/16 → gives you many IPs to use inside the VPC.
    3. Each subnet gets a portion of that range.
    4. AWS supports both IPv4 and IPv6.
    5. You can also use Elastic IPs for public access (fixed IPs that don’t change).

Network Access Control List (NACL)

    1. Works at the subnet level.
    2. Controls traffic entering and leaving the subnet.
    3. Rules are stateless → you must explicitly allow both inbound and outbound traffic.
    4. Useful for an extra layer of security beyond security groups.
    
Security Group

    1. Works at the instance level (attached to EC2, RDS, etc.).
    2. Acts like a firewall for each resource.
    3. Controls inbound and outbound traffic.
    4. Rules are stateful → if you allow inbound traffic, the response is automatically allowed outbound.

Routing

    1. Routing decides where traffic goes inside the VPC.
    2. Managed using Route Tables.
    3. Each subnet is linked to a route table.
    
    Routes can point to:
    4. Local VPC (default)
    5. Internet Gateway (for public access)
    6. NAT Gateway (for private subnet outbound access)
    7. Peering connections / Transit Gateway (for connecting other VPCs or networks)

Gateways 

    1. Internet Gateway (IGW): Connects your VPC to the internet.
    2. NAT Gateway: Lets private subnets go out to the internet securely.
    3. VPN Gateway: Connects your AWS VPC to your on‑premises network using a secure tunnel.

Endpoints

    Allow your VPC to connect privately to AWS services (like S3, DynamoDB) without using the internet.
    Two types:
    1. Interface Endpoints (via ENI).
    2. Gateway Endpoints (for S3/DynamoDB).

Peering connections

    1. Connect two VPCs directly so they can talk to each other using private IPs.
    2. Useful when you want resources in different VPCs to communicate.
    3. No transitive routing (only between the two VPCs).
    
Traffic Mirroring

    1. Captures and copies network traffic from ENIs (Elastic Network Interfaces).
    2. Used for monitoring, troubleshooting, or security analysis.

Transit gateways

    1. A central hub to connect multiple VPCs and on‑premises networks.
    2. Simplifies complex networking compared to multiple peering connections.
    3. Supports transitive routing (VPC A → TGW → VPC B).

VPC Flow Logs

    1. Records information about IP traffic going in and out of your VPC, subnets, or ENIs.
    2. Useful for monitoring, troubleshooting, and security audits.

VPN connections

    1. Secure tunnels between your AWS VPC and your on‑premises network.
    2. Uses IPSec encryption.
    3. Enables hybrid cloud setups.

NAT Gateway
    
    A NAT Gateway (Network Address Translation Gateway) is a managed AWS service that lets resources in a private subnet connect to the internet or other AWS services, while keeping them hidden from incoming internet traffic.
    How It Works
    1. Private subnet resources send traffic to the NAT Gateway.
    2. NAT Gateway translates their private IPs into its own public IP.
    3. Traffic goes out to the internet.

## Resources 

VPC with servers in private subnets and NAT

https://docs.aws.amazon.com/vpc/latest/userguide/vpc-example-private-subnets-nat.html

![image](https://github.com/iam-veeramalla/aws-devops-zero-to-hero/assets/43399466/89d8316e-7b70-4821-a6bf-67d1dcc4d2fb)
