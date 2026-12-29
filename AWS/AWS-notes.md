# AWS Notes

## AWS cloud history
- 2002: launched internally at Amazon
- 2004: launched publicly with SQS (Simple Queue Service), helping companies manage message queues and scale efficiently
- 2006: relaunched publicly with SQS, S3 and EC2, making it much easier to store files and run servers in the cloud
- 2007: launched in Europe

## AWS cloud facts (2019 figures from the course)
- $35 billion in revenue
- 47% of the cloud market
- Consistently named a Leader in Gartner's Magic Quadrant for cloud infrastructure
- Over 1 million active users

## AWS global infrastructure

### AWS regions
- AWS has regions all around the world, with names like `eu-west-2` (London)
- A region is a cluster of data centres
- Regions give high availability: if one data centre goes down, AWS can switch to another in the same region
- Most AWS services are region-scoped

### How to choose a region
- **Compliance:** data governance and legal requirements. Data never leaves a region without your explicit permission
- **Proximity to customers:** reduces latency. For users in London, `eu-west-2` (London) gives the lowest latency
- **Available services:** new services and features are not available in every region
- **Pricing:** varies from region to region

### Availability Zones (AZs)
- Each region has multiple Availability Zones (usually 3, min 3, max 6)
- Each AZ is one or more separate data centres with redundant power, networking and connectivity
- AZs are separated from each other so they are isolated from disasters
- They are connected with high-bandwidth, ultra-low-latency networking
- Example: like running 3 print shops across London. If one shuts down, orders automatically go to the other two, so the business keeps running

### Points of presence (PoPs)
- Amazon has 400+ points of presence in 90+ cities across 40+ countries
- They deliver content to end users with lower latency

## AWS Identity and Access Management (IAM)

### Users and groups
- When you create an AWS account, a root user is created automatically
- The root account should not be used for everyday work or shared
- Instead, create IAM users with their own credentials and give them only the permissions they need
- Users are people within your organisation and can be grouped
- Groups only contain users, not other groups
- Putting users in groups makes it easier to assign permissions

### Root vs IAM users
- Root can do everything automatically
- A new IAM user starts with zero permissions
- An IAM user can do anything it has been given permission for, including creating groups and users
- Normal setup: log in as root once, create an `Admins` group with `AdministratorAccess`, create an IAM user in that group, turn on MFA for root, then use the IAM user from then on

### IAM permissions
- Users or groups can be assigned JSON documents called policies
- Policies define the permissions of users
- AWS follows the **least privilege principle**: don't give more permissions than needed

## IAM policy structure

An IAM policy is a permission slip written in JSON. It says who can do what, to which resource.

### Example policy

```json
{
  "Version": "2012-10-17",
  "Id": "S3-Account-Permissions",
  "Statement": [
    {
      "Sid": "1",
      "Effect": "Allow",
      "Principal": {
        "AWS": ["arn:aws:iam::<account-id>:root"]
      },
      "Action": [
        "s3:GetObject",
        "s3:PutObject"
      ],
      "Resource": ["arn:aws:s3:::mybucket/*"]
    }
  ]
}
```

In plain English: allow this account to read and upload files in the bucket `mybucket`.

### A policy consists of

| Part | What it means | Required? |
|---|---|---|
| Version | Policy language version. Always `"2012-10-17"` (a fixed value, not today's date) | Yes |
| Id | A name for the policy | No |
| Statement | One or more rules | Yes |

### A statement consists of

| Part | What it means | Example |
|---|---|---|
| Sid | A name for the statement (optional) | `"1"` |
| Effect | Allow or Deny | `"Allow"` |
| Principal | Who the policy applies to (account, user or role) | `arn:aws:iam::<account-id>:root` |
| Action | What they can or cannot do | `s3:GetObject` (read), `s3:PutObject` (upload) |
| Resource | Which resource the actions apply to | `arn:aws:s3:::mybucket/*` (`/*` = every file) |
| Condition | When the policy is in effect (optional) | e.g. only from a certain IP |

### Memory trick
Every statement answers four questions:
- Who? = Principal
- Can or can't? = Effect
- Do what? = Action
- To what? = Resource

### Good to know
- `Principal` only appears in policies attached to a resource, such as an S3 bucket policy
- Policies attached to a user or group have no `Principal`, because the "who" is whoever the policy is attached to
- `Effect` must be written `Allow` or `Deny` with a capital letter
- An ARN (Amazon Resource Name) is the unique ID of any AWS resource

## Password policies
Strong passwords mean better security for the account. In AWS you can set a password policy to:
- Set a minimum password length
- Require specific character types: uppercase, lowercase, numbers and non-alphanumeric characters
- Allow all IAM users to change their own passwords
- Require users to change their passwords after a set time
- Prevent password reuse

## 3 ways to access AWS

| Method | Protected by |
|---|---|
| AWS Management Console | Username, password (and MFA) |
| AWS CLI | Access keys |
| AWS SDK | Access keys |

### AWS CLI
- A tool that lets you interact with AWS services using commands in your terminal
- Gives direct access to the public APIs of AWS services
- Open source
- An alternative to using the console

### AWS SDK
- Language-specific APIs (e.g. Python, JavaScript)
- Lets you access and manage AWS services programmatically
- Embedded inside your application

## AWS CLI commands

Every command follows the same pattern: `aws <service> <action>`

| Command | What it does |
|---|---|
| `aws --version` | Shows which version of the AWS CLI is installed |
| `aws configure` | Sets up the CLI with your access key, secret key and default region |
| `aws sts get-caller-identity` | Shows who you are logged in as (user ID, account and ARN) |
| `aws iam list-users` | Lists all IAM users in the account |
| `aws help` | Shows general help |
| `aws <service> help` | Shows help for one service, e.g. `aws iam help` |

### Safety rules
- Never screenshot, paste or write down access keys
- `aws configure` saves keys in `~/.aws/credentials`, which is outside the repo, so they never get pushed
- The output of `get-caller-identity` and `list-users` contains the account ID, so don't share it
- If a key is ever exposed, deactivate and delete it in IAM, then create a new one

## IAM roles for services
- Some AWS services need to perform actions on your behalf
- To allow this, you give the service permissions using an IAM role
- Examples: an EC2 instance role, or a Lambda function role

## IAM security tools

| Tool | Level | What it shows |
|---|---|---|
| IAM Credential Report | Account level | A report listing all users in the account and the status of their credentials |
| IAM Access Advisor | User level | The service permissions granted to a user and when those services were last accessed |

Access Advisor helps with least privilege: if a permission is never used, remove it.

## IAM guidelines and best practices

- Don't use the root account except for AWS account setup
- One physical user = one AWS user. Never share logins
- Assign users to groups, and assign permissions to groups rather than to individual users
- Create a strong password policy
- Use and enforce Multi-Factor Authentication (MFA)
- Create and use roles to give permissions to AWS services
- Use access keys for programmatic access (CLI / SDK)
- Audit the permissions in your account using the IAM Credential Report and IAM Access Advisor
- Never share IAM users or access keys

### What I did in practice
- Created an IAM user for daily work instead of using root
- Used access keys only for the AWS CLI, stored in `~/.aws/credentials` outside the repo
- When a key was exposed in a screenshot, I deactivated and deleted it, then created a new one


## EC2 & Compute

### EC2 (Elastic Compute Cloud)
- Part of Infrastructure as a Service (IaaS): you rent virtual machines (VMs) from AWS
- EC2 mainly consists of:
  - Renting virtual machines (EC2 instances)
  - Storing data on virtual drives (EBS)
  - Distributing load across machines (ELB, Elastic Load Balancer)
  - Scaling services automatically (Auto Scaling Groups)
- Knowing EC2 is fundamental to understanding how the cloud works

### EC2 sizing and configuration options
- **Operating system:** Linux, Windows or macOS
- **Compute power:** how many CPU cores
- **Memory:** how much RAM
- **Storage:**
  - Network-attached: EBS and EFS
  - Hardware: EC2 Instance Store
- **Network card:** speed of the card, and public IP address
- **Firewall:** security group
- **Bootstrap script:** EC2 user data

### EC2 user data
- You can bootstrap an instance using an EC2 user data script
- Bootstrapping means running commands automatically when a machine starts
- The script only runs once, the first time the instance starts
- Used to automate tasks such as:
  - Installing updates
  - Installing software
  - Downloading common files from the internet
- The user data script runs as the root user

Example user data script:

```bash
#!/bin/bash
# Update the system and install a web server
yum update -y
yum install -y httpd
systemctl start httpd
systemctl enable httpd
echo "<h1>Hello from $(hostname -f)</h1>" > /var/www/html/index.html
```

### EC2 instance types

| Type | Best for |
|---|---|
| General purpose | A balance of compute, memory and networking, e.g. web servers |
| Compute optimised | CPU-heavy tasks, e.g. batch processing, gaming servers |
| Memory optimised | Processing large data sets in memory, e.g. databases, caches |
| Storage optimised | High read/write on local storage, e.g. data warehouses |
| Accelerated computing | GPUs and other hardware accelerators, e.g. machine learning |
| HPC optimised | High performance computing, e.g. large scientific simulations |

### Instance naming convention

Example: `m5.2xlarge`

| Part | Meaning |
|---|---|
| `m` | Instance class (here, general purpose) |
| `5` | Generation (newer = better hardware) |
| `2xlarge` | Size within the class (more CPU and RAM) |

### Launching and connecting to an instance (what I did)
1. Launched an Amazon Linux instance on a free tier eligible instance type
2. Created a key pair and downloaded the `.pem` file
3. Restricted the key's permissions: `chmod 400 <key-name>.pem`
4. Connected with SSH:

```bash
ssh -i <key-name>.pem ec2-user@<public-dns>
```

5. On first connection, typed `yes` to trust the server's fingerprint (saved to `~/.ssh/known_hosts`)

### Troubleshooting: SSH timed out
- **Problem:** `ssh` hung, then said "Operation timed out"
- **Cause:** the security group SSH rule only allowed my IPv6 address, but ssh was connecting over IPv4
- **Fix:** deleted the IPv6 rule and added a new SSH rule with my IPv4 address as a CIDR block (`<my-ip>/32`). A single rule cannot be both IPv4 and IPv6
- **Lesson:** "timed out" usually means a firewall or security group is blocking the connection

### Cleaning up to avoid charges
- Terminated the instances when finished
- Deleted the key pair and the local `.pem` file
- Things that can still cost money after an instance is gone: unattached Elastic IPs, leftover EBS volumes and snapshots
- Things that are free to keep: security groups and key pairs
- Never keep `.pem` files inside a repo folder