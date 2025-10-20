# Step-by-Step Guide to Build a Serverless Inventory System on AWS 
Building a serverless inventory system on AWS involves creating a fully functional inventory system that processes data, stores it, and sends real-time alerts, without managing any infrastructure or servers. In this lab, I will walk you step-by-step through the process to **build a serverless inventory system using AWS services like S3, Lambda, DynamoDB, and SNS**. I will break down the process in three parts : 

- **Part I : Trigger Lambda with S3 File Upload**
- **Part II : Store File Data in DynamoDB**
- **Part III : Send Alerts When Inventory Is Out of Stock**

## Part I : Trigger Lambda with S3 File Upload
This first part of the lab is a comprehensive step-by-step guide that will walk you through the steps to trigger Lambda with an S3 file upload. The purpose of this part of the lab is to learn how to  : 
- Create an S3 bucket
- Create and deploy a Lambda function
- Trigger the Lambda function with file uploads
- View output logs in CloudWatch

**Step 1 : Create an S3 Bucket**
- Go to the AWS Console and search for S3
- Click Create bucket
- Name your bucket: **my-inventory-bucket-latefa**
- Leave the rest of the settings as default
- Click Create bucket

**Step 2 : Create a Lambda Function**
- Go to the AWS Console and search for Lambda.
- Click Create function
- Choose Author from scratch
- Set the function name : **ReadFileFromS3**
- Runtime : Python 3.9
- Permissions : Create a new role with basic Lambda permissions
- Click Create Function

**Step 3 : Add Code to Lambda**
- Scroll down to the Code Section
- Delete the existent code and paste a new code :
- Click Deploy

**Step 4 : Add S3 Trigger to Lambda**
- Scroll to the top and click + Add trigger
- Choose S3
- Select the bucket you created in Step 1
- Under Event type, choose : All object create events
- Check the permissions box in order to give Lambda permission to read from the bucket
- Click Add

**Step 5 : Upload the File**
- Go to your S3 bucket
- Click Upload → Add files
- Upload the provided file : **test.txt**
- Click Upload

**Step 6: View Logs in CloudWatch**
- Go to AWS Console and search for CloudWatch
- In the left menu, click Logs → Log groups
- Find and click on this log group :  **/aws/lambda/ReadFileFromS3**
- Click the latest log stream. **Expected output :** You should see the Lambda output and event data details printed.
- Delete the existent code and paste a new code :
- Click Deploy
