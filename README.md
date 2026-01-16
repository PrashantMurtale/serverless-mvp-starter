# ⚡ Serverless MVP Starter

**A production-ready boilerplate for launching scalable, zero-cost APIs on AWS.**

[![Terraform](https://img.shields.io/badge/Terraform-1.0+-7B42BC?style=flat-square&logo=terraform&logoColor=white)]()
[![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=flat-square&logo=amazonaws&logoColor=white)]()
[![Python](https://img.shields.io/badge/Python-3.9-3776AB?style=flat-square&logo=python&logoColor=white)]()

---

## 🚀 Why Use This?

Startups need speed and low costs. This template provides a fully automated backend infrastructure that **scales to millions of users but costs $0 until you have traffic.**

**Includes:**
*   ✅ **AWS Lambda:** Serverless compute (Python).
*   ✅ **API Gateway:** HTTP REST API endpoints.
*   ✅ **DynamoDB:** NoSQL Database (On-demand pricing).
*   ✅ **Terraform:** Infrastructure as Code (1-command deploy).

---

## 🛠️ Architecture

Users -> [API Gateway] -> [Lambda (Python)] -> [DynamoDB]

---

## 🏁 Quick Start

**Prerequisites:**
*   AWS CLI configured
*   Terraform installed

**1. Clone Repo**
```bash
git clone https://github.com/PrashantMurtale/serverless-mvp-starter.git
cd serverless-mvp-starter
```

**2. Deploy Infrastructure**
```bash
cd infrastructure
terraform init
terraform apply -auto-approve
```

**3. Test Your API**
Terraform will output your `api_url`.
```bash
# Create Item
curl -X POST https://xyz.execute-api.us-east-1.amazonaws.com/items \
     -d '{"name": "My MVP Product", "price": 99}'

# Get Items
curl https://xyz.execute-api.us-east-1.amazonaws.com/items
```

---

## 💼 Freelance Services

Need a custom backend for your mobile app or SaaS? I can extend this template with:
1.  **Authentication:** AWS Cognito integration.
2.  **Payments:** Stripe Webhook integration.
3.  **Real-time:** WebSockets for chat apps.

[**Contact Me**](mailto:prashantmurtale@gmail.com)
