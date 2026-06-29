# AWS Deployment Guide

Complete guide to deploying the Monthly Expense Tracker application to AWS.

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Deployment Options](#deployment-options)
3. [Option 1: AWS Elastic Beanstalk (Recommended)](#option-1-aws-elastic-beanstalk-recommended)
4. [Option 2: AWS EC2](#option-2-aws-ec2)
5. [Option 3: AWS Lambda + API Gateway](#option-3-aws-lambda--api-gateway)
6. [Database Setup](#database-setup)
7. [Environment Configuration](#environment-configuration)
8. [Security Best Practices](#security-best-practices)
9. [Monitoring and Maintenance](#monitoring-and-maintenance)

---

## Prerequisites

Before deploying to AWS, ensure you have:

- AWS Account with appropriate permissions
- AWS CLI installed and configured
- Git installed
- Python 3.8+ installed locally
- Basic understanding of AWS services

**Install AWS CLI:**
```bash
# Windows (using pip)
pip install awscli

# macOS
brew install awscli

# Linux
sudo apt-get install awscli
```

**Configure AWS CLI:**
```bash
aws configure
# Enter your AWS Access Key ID
# Enter your AWS Secret Access Key
# Enter your default region (e.g., us-east-1)
# Enter output format (json)
```

---

## Deployment Options

### Comparison Table

| Feature | Elastic Beanstalk | EC2 | Lambda |
|---------|------------------|-----|--------|
| **Ease of Setup** | ⭐⭐⭐⭐⭐ Easy | ⭐⭐⭐ Moderate | ⭐⭐ Complex |
| **Cost** | $$ Medium | $ Low | $ Very Low |
| **Scalability** | Auto-scaling | Manual | Auto-scaling |
| **Maintenance** | Low | High | Very Low |
| **Best For** | Production apps | Full control | Serverless |

---

## Option 1: AWS Elastic Beanstalk (Recommended)

Elastic Beanstalk is the easiest way to deploy Flask applications to AWS.

### Step 1: Prepare Application

1. **Install EB CLI:**
```bash
pip install awsebcli
```

2. **Create `.ebignore` file:**
```bash
# Create .ebignore in project root
cat > .ebignore << EOF
venv/
__pycache__/
*.pyc
*.pyo
.env
.git/
.vscode/
instance/
*.db
EOF
```

3. **Create `Procfile`:**
```bash
# Create Procfile in project root
cat > Procfile << EOF
web: gunicorn run:app --bind 0.0.0.0:8000 --workers 4
EOF
```

4. **Update `requirements.txt`:**
```bash
# Add gunicorn to requirements.txt
echo "gunicorn==21.2.0" >> requirements.txt
```

5. **Create `.ebextensions/python.config`:**
```bash
mkdir -p .ebextensions
cat > .ebextensions/python.config << EOF
option_settings:
  aws:elasticbeanstalk:container:python:
    WSGIPath: run:app
  aws:elasticbeanstalk:application:environment:
    FLASK_ENV: production
    PYTHONPATH: /var/app/current
EOF
```

### Step 2: Initialize Elastic Beanstalk

```bash
# Initialize EB application
eb init -p python-3.11 expense-tracker --region us-east-1

# Create environment
eb create expense-tracker-env

# This will:
# - Create an EC2 instance
# - Set up load balancer
# - Configure auto-scaling
# - Deploy your application
```

### Step 3: Configure Environment Variables

```bash
# Set environment variables
eb setenv SECRET_KEY="your-super-secret-key-change-this" \
         FLASK_ENV="production" \
         DATABASE_URL="postgresql://user:pass@host:5432/dbname"
```

### Step 4: Deploy Updates

```bash
# Deploy new version
eb deploy

# Open application in browser
eb open

# View logs
eb logs

# Check status
eb status
```

### Step 5: Set Up Database (RDS)

```bash
# Create RDS PostgreSQL instance
aws rds create-db-instance \
    --db-instance-identifier expense-tracker-db \
    --db-instance-class db.t3.micro \
    --engine postgres \
    --master-username admin \
    --master-user-password YourPassword123! \
    --allocated-storage 20

# Get RDS endpoint
aws rds describe-db-instances \
    --db-instance-identifier expense-tracker-db \
    --query 'DBInstances[0].Endpoint.Address'

# Update DATABASE_URL environment variable
eb setenv DATABASE_URL="postgresql://admin:YourPassword123!@your-rds-endpoint:5432/expense_tracker"
```

---

## Option 2: AWS EC2

Deploy on a virtual server with full control.

### Step 1: Launch EC2 Instance

1. **Go to AWS Console → EC2 → Launch Instance**
2. **Choose AMI:** Ubuntu Server 22.04 LTS
3. **Instance Type:** t2.micro (free tier) or t2.small
4. **Configure Security Group:**
   - SSH (22) - Your IP
   - HTTP (80) - 0.0.0.0/0
   - HTTPS (443) - 0.0.0.0/0
   - Custom TCP (5000) - 0.0.0.0/0 (for testing)
5. **Create/Select Key Pair** and download `.pem` file

### Step 2: Connect to EC2

```bash
# Change key permissions
chmod 400 your-key.pem

# Connect via SSH
ssh -i your-key.pem ubuntu@your-ec2-public-ip
```

### Step 3: Install Dependencies

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and pip
sudo apt install python3-pip python3-venv nginx -y

# Install PostgreSQL (optional)
sudo apt install postgresql postgresql-contrib -y
```

### Step 4: Deploy Application

```bash
# Clone repository
git clone https://github.com/yourusername/expense-tracker.git
cd expense-tracker

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install gunicorn

# Create .env file
nano .env
# Add your environment variables

# Test application
gunicorn run:app --bind 0.0.0.0:5000
```

### Step 5: Configure Nginx

```bash
# Create Nginx configuration
sudo nano /etc/nginx/sites-available/expense-tracker

# Add this configuration:
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }

    location /static {
        alias /home/ubuntu/expense-tracker/app/static;
    }
}

# Enable site
sudo ln -s /etc/nginx/sites-available/expense-tracker /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### Step 6: Create Systemd Service

```bash
# Create service file
sudo nano /etc/systemd/system/expense-tracker.service

# Add this content:
[Unit]
Description=Expense Tracker Flask Application
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/expense-tracker
Environment="PATH=/home/ubuntu/expense-tracker/venv/bin"
ExecStart=/home/ubuntu/expense-tracker/venv/bin/gunicorn run:app --bind 127.0.0.1:5000 --workers 4

[Install]
WantedBy=multi-user.target

# Start service
sudo systemctl start expense-tracker
sudo systemctl enable expense-tracker
sudo systemctl status expense-tracker
```

---

## Option 3: AWS Lambda + API Gateway

Serverless deployment for cost-effective scaling.

### Step 1: Install Zappa

```bash
pip install zappa
```

### Step 2: Initialize Zappa

```bash
zappa init
```

### Step 3: Configure `zappa_settings.json`

```json
{
    "production": {
        "app_function": "run.app",
        "aws_region": "us-east-1",
        "profile_name": "default",
        "project_name": "expense-tracker",
        "runtime": "python3.11",
        "s3_bucket": "expense-tracker-deployments",
        "environment_variables": {
            "FLASK_ENV": "production"
        }
    }
}
```

### Step 4: Deploy

```bash
# Deploy to Lambda
zappa deploy production

# Update deployment
zappa update production

# View logs
zappa tail production

# Undeploy
zappa undeploy production
```

---

## Database Setup

### Option A: Amazon RDS (Recommended for Production)

**PostgreSQL:**
```bash
# Create RDS instance
aws rds create-db-instance \
    --db-instance-identifier expense-tracker-db \
    --db-instance-class db.t3.micro \
    --engine postgres \
    --engine-version 15.3 \
    --master-username admin \
    --master-user-password SecurePassword123! \
    --allocated-storage 20 \
    --vpc-security-group-ids sg-xxxxxxxx \
    --publicly-accessible

# Connection string
DATABASE_URL=postgresql://admin:SecurePassword123!@endpoint.rds.amazonaws.com:5432/expense_tracker
```

### Option B: SQLite (Development/Small Scale)

Keep using SQLite but store database file in persistent storage:
- Elastic Beanstalk: Use EFS (Elastic File System)
- EC2: Store in `/var/app/data/`
- Lambda: Not recommended (use RDS instead)

---

## Environment Configuration

### Production `.env` File

```env
# Flask Configuration
FLASK_ENV=production
SECRET_KEY=generate-a-strong-random-key-here
PORT=5000

# Database
DATABASE_URL=postgresql://user:pass@host:5432/dbname

# Security
SESSION_COOKIE_SECURE=True
SESSION_COOKIE_HTTPONLY=True
SESSION_COOKIE_SAMESITE=Lax

# AWS (if needed)
AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
AWS_REGION=us-east-1
```

### Generate Secure SECRET_KEY

```python
python -c "import secrets; print(secrets.token_hex(32))"
```

---

## Security Best Practices

### 1. Use HTTPS

**Get Free SSL Certificate with Let's Encrypt:**
```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx

# Get certificate
sudo certbot --nginx -d yourdomain.com

# Auto-renewal
sudo certbot renew --dry-run
```

### 2. Configure Security Groups

**Elastic Beanstalk/EC2:**
- Allow HTTPS (443) from anywhere
- Allow HTTP (80) from anywhere (redirect to HTTPS)
- Allow SSH (22) from your IP only
- Deny all other inbound traffic

### 3. Enable AWS WAF

```bash
# Create WAF Web ACL
aws wafv2 create-web-acl \
    --name expense-tracker-waf \
    --scope REGIONAL \
    --default-action Allow={} \
    --rules file://waf-rules.json
```

### 4. Set Up CloudWatch Alarms

```bash
# CPU utilization alarm
aws cloudwatch put-metric-alarm \
    --alarm-name high-cpu \
    --alarm-description "Alert when CPU exceeds 80%" \
    --metric-name CPUUtilization \
    --namespace AWS/EC2 \
    --statistic Average \
    --period 300 \
    --threshold 80 \
    --comparison-operator GreaterThanThreshold
```

### 5. Enable Backup

**RDS Automated Backups:**
```bash
aws rds modify-db-instance \
    --db-instance-identifier expense-tracker-db \
    --backup-retention-period 7 \
    --preferred-backup-window "03:00-04:00"
```

---

## Monitoring and Maintenance

### CloudWatch Logs

```bash
# View logs (Elastic Beanstalk)
eb logs

# View logs (EC2)
sudo journalctl -u expense-tracker -f

# View logs (Lambda)
zappa tail production
```

### Performance Monitoring

1. **Enable CloudWatch Metrics**
2. **Set up CloudWatch Dashboard**
3. **Configure SNS notifications**
4. **Use AWS X-Ray for tracing**

### Regular Maintenance

```bash
# Update application (Elastic Beanstalk)
git pull origin main
eb deploy

# Update application (EC2)
cd /home/ubuntu/expense-tracker
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
sudo systemctl restart expense-tracker

# Database backup
pg_dump -h your-rds-endpoint -U admin expense_tracker > backup.sql
```

---

## Cost Estimation

### Elastic Beanstalk (Recommended)
- **t2.micro instance:** ~$8/month
- **RDS db.t3.micro:** ~$15/month
- **Load Balancer:** ~$18/month
- **Total:** ~$41/month

### EC2 Only
- **t2.micro instance:** ~$8/month
- **RDS db.t3.micro:** ~$15/month
- **Total:** ~$23/month

### Lambda (Serverless)
- **Lambda:** ~$0-5/month (depends on traffic)
- **API Gateway:** ~$3.50/million requests
- **RDS:** ~$15/month
- **Total:** ~$18-23/month

---

## Troubleshooting

### Common Issues

**1. Application won't start:**
```bash
# Check logs
eb logs
# or
sudo journalctl -u expense-tracker -f
```

**2. Database connection errors:**
```bash
# Test connection
psql -h your-rds-endpoint -U admin -d expense_tracker

# Check security groups
aws ec2 describe-security-groups --group-ids sg-xxxxxxxx
```

**3. Static files not loading:**
```bash
# Collect static files
python -c "from app import app; app.static_folder"

# Check Nginx configuration
sudo nginx -t
```

---

## Additional Resources

- [AWS Elastic Beanstalk Documentation](https://docs.aws.amazon.com/elasticbeanstalk/)
- [AWS EC2 Documentation](https://docs.aws.amazon.com/ec2/)
- [AWS Lambda Documentation](https://docs.aws.amazon.com/lambda/)
- [Flask Deployment Options](https://flask.palletsprojects.com/en/latest/deploying/)

---

## Support

For deployment issues:
1. Check AWS CloudWatch logs
2. Review application logs
3. Verify environment variables
4. Test database connectivity
5. Check security group rules

---

**Last Updated:** June 2026