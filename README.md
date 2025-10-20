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

Part 2 :  Step-by-Step Guide to Store a File Data in DynamoDB

This second part of the lab is a comprehensive step-by-step guide that will walk you through the steps to store a File Data in DynamoDB. The purpose of this part of the lab is to learn how to  :
process CSV files with Lambda
store structured data in DynamoDB
Set up the required permissions
S3, Lambda, and DynamoDB work together
Step 1: Create a DynamoDB Table
Go to the AWS Console and search for DynamoDB
Click Create table
Table name: Inventory
Partition key: Store (type: String)
Sort key: Item (type: String)
Leave all other settings as default
Click Create table

Step 2: Update Your Lambda Code
Go to your existing Lambda function: ReadFileFromS3
Scroll down to the Code section
Delete the old code
Paste the new code 
Click Deploy

Step 3: Upload the New File
Go to your S3 bucket

Click Upload → Add files
Upload the file named: lab2_part2_test.txt








Click Upload

Step 4: Set up Lambda Role permissions to access DynamoDB and S3 services

Attach an IAM role to your lambda function with full access to Dynamodb and S3 Read access.

Go to the Lambda console
Click on your function: ReadFileFromS3

Scroll to the Configuration tab → choose Permissions
Under Execution Role, click on the role name to open IAM service.


Attach DynamoDB IAM Permissions
In IAM, go to Permissions

Click Add permissions → Attach policies
Search for AmazonDynamoDBFullAccess
Select it and click Attach policy



Attach S3 IAM Permissions
In IAM, go to Permissions
Click Add permissions → Attach policies
Search for AmazonS3ReadOnlyAccess
Select it and click Attach policy




After attaching the permissions, re-upload your test.txt file to your S3 bucket.
Go to S3 console
Click on your bucket : my-inventory-bucket-latefa
Delete the previous test.txt file and re-upload it.



Step 5: View the Results in DynamoDB
Go to DynamoDB → Tables → click on Inventory


Click Explore table items
You should see the data from the file appear as new rows in the table


Part 3 : Step-by-Step Guide to send Alerts When Inventory Is Out of Stock

This third part of the lab is a comprehensive step-by-step guide that will walk you through the steps to send Alerts When Inventory Is Out of Stock. The purpose of this part of the lab is to learn how to  : 
use DynamoDB Streams to trigger a Lambda function
check if inventory is out of stock
send real-time notifications using Amazon SNS
Step 1: Create an SNS Topic
Go to the AWS Console and search for SNS
Click Create topic
Choose Standard
Name: NoStock
Click Create topic
Step 2: Subscribe to the Topic
Inside the topic, click Create subscription
Choose Protocol: Email (or SMS if you prefer)
Enter your email address (or phone number)
Go to your email inbox and click the confirmation link -> Now you will get a message when stock is 0.

Step 3: Create a New Lambda Function
Go to Lambda and Click Create function
Click : Author from scratch
Name: CheckStockAlerts
Runtime: Python 3.9
Choose or create a new role with SNS permissions
Click Create Function
Paste the code provided 
Click Deploy
Step 4: Turn on DynamoDB Streams
Go to the DynamoDB service
Click on your table: Inventory
Go to the Exports and streams tab 
Click on Manage Streams
Enable stream with: New and old images
Click Turn on Stream

Step 5 : Set up Lambda Role permissions to access DynamoDB service

Attach an IAM role to your lambda function with full access to Dynamodb access.

Go to the Lambda console
Click on your function: CheckStockAlerts

Scroll to the Configuration tab → choose Permissions
Under Execution Role, click on the role name to open IAM service.




Attach DynamoDB IAM Permissions
In IAM, go to Permissions
Click Add permissions → Attach policies
Search for AmazonDynamoDBFullAccess
Select it and click Attach policy

Step 6 : Connect DynamoDB to Lambda
Go back to your CheckStockAlerts Lambda function
Scroll to Triggers → Click + Add trigger
Choose DynamoDB
Select your table: Inventory
Set Batch size = 1
Click Add
Step 7 : Test It All Together
Upload a new test.txt file to your S3 bucket 
Go to your S3 bucket





Click Upload → Add files
Upload the file named: lab2_part3_test.txt
Click Upload

The original Lambda function will read the file and insert data into DynamoDB, to view the results in DynamoDB : 
Go to DynamoDB → Tables → click on Inventory
Click Explore table items : You should see the data from the file appear as new rows in the table
The new Lambda function (CheckStockAlerts) will be triggered. If any item has a Count of 0, you’ll receive a message from SNS. To check the lambda function and SNS subscription logs:
Go to CloudWatch —> Log groups 
Click on /aws/lambda/CheckStockAlerts


Summary
This breakdown not only provides a step-by-step guide to send Alerts When Inventory Is Out of Stock, using the AWS services : 
DynamoDB to store the inventory
DynamoDB Streams to trigger the function when data is added
AWS Lambda to check if stock is 0
Amazon SNS to send alert messages to your email or phone
IAM to set up permissions
But also, provides an overview of how those services function together, from creating a new Lambda function to setting it to run every time new data is added to the DynamoDB table, checking if any item has a stock of 0 and sending an alert by email or text message using SNS (Amazon Simple Notification Service).
In summary, the purpose of this third part of the lab was to walk you through the process of building a working alert system, using 4 AWS services together (S3, Lambda, DynamoDB, SNS) and assimilating how they function together. As well as, creating real-time monitoring.


- Delete the existent code and paste a new code :
- Click Deploy
