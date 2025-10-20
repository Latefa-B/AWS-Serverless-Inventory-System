# Step-by-Step Guide to Build a Serverless Inventory System on AWS 
Building a serverless inventory system on AWS involves creating a fully functional inventory system that processes data, stores it, and sends real-time alerts, without managing any infrastructure or servers. In this lab, I will walk you step-by-step through the process to **build a serverless inventory system using AWS services like S3, Lambda, DynamoDB, and SNS**. I will break down the process in three parts : 

**Part I : Trigger Lambda with S3 File Upload**
**Part II : Store File Data in DynamoDB**
**Part III : Send Alerts When Inventory Is Out of Stock**

## Part I : Trigger Lambda with S3 File Upload
This first part of the lab is a comprehensive step-by-step guide that will walk you through the steps to trigger Lambda with an S3 file upload. The purpose of this part of the lab is to learn how to  : 
- **Create an S3 bucket**
- **Create and deploy a Lambda function**
- **Trigger the Lambda function with file uploads**
- **View output logs in CloudWatch**
