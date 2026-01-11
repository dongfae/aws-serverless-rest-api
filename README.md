# AWS Serverless REST API

## Overview
This project demonstrates a serverless REST API built on AWS using Lambda, API Gateway, and DynamoDB.  
The API allows users to create and retrieve items using HTTP requests.

## Architecture
Client → API Gateway → Lambda → DynamoDB

## AWS Services Used
- AWS Lambda
- Amazon API Gateway (REST API)
- Amazon DynamoDB
- AWS IAM
- Amazon CloudWatch

## Features
- Fully serverless backend
- Auto-scaling and high availability
- Secure access using IAM roles
- Tested using Insomnia REST Client

## API Endpoints
### POST /items
Creates a new item and returns a generated UUID.

### GET /items?id={id}
Retrieves an item by ID.

## Security
- Least-privilege IAM role for Lambda
- No hard-coded credentials

## Cost Considerations
- Pay-per-request pricing
- No always-on infrastructure

## API Validation

The API was tested using Insomnia.

### Create Item (POST)
- Endpoint: /items
- Returns a generated UUID

### Retrieve Item (GET)
- Query parameter: id
- Returns the stored item from DynamoDB

Example response:
```json
{
  "id": "c1e69aa1-6077-422f-8df5-f6380ce3d27f",
  "name": "Test from Insomnia"
}

## What I Learned
- Designing serverless architectures
- Implementing REST APIs with API Gateway
- Applying IAM security best practices
