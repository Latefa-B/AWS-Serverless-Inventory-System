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

<img width="1443" height="583" alt="1" src="https://github.com/user-attachments/assets/8de4b9a5-035d-43f8-9300-f7a26739dbc1" />


- Click Create bucket

<img width="1439" height="580" alt="2" src="https://github.com/user-attachments/assets/6d834f93-ee4f-4482-864a-2bb6b8006cc6" />


- Name your bucket: **my-inventory-bucket-latefa**

<img width="1426" height="550" alt="3" src="https://github.com/user-attachments/assets/16176682-57d4-4ef0-a80b-451f57af3236" />


- Leave the rest of the settings as default

<img width="1426" height="596" alt="4" src="https://github.com/user-attachments/assets/372d8dce-3e01-4bfa-b94f-4e0c391219d6" />
<img width="1441" height="620" alt="5" src="https://github.com/user-attachments/assets/f511f4d3-a566-4e90-bf22-1f26d8ef4293" />
<img width="1430" height="439" alt="6" src="https://github.com/user-attachments/assets/034c161b-7007-4890-ba1c-2791322a1197" />


- Click Create bucket
<img width="1448" height="616" alt="7" src="https://github.com/user-attachments/assets/93b64ba6-06c3-432c-a6a2-bc0b059c9da0" />

---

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

## Part II : Store a File Data in DynamoDB

This second part of the lab is a comprehensive step-by-step guide that will walk you through the steps to store a File Data in DynamoDB. The purpose of this part of the lab is to learn how :
- to process CSV files with Lambda
- to store structured data in DynamoDB
- to set up the required permissions
- S3, Lambda, and DynamoDB work together

**Step 1: Create a DynamoDB Table**
- Go to the AWS Console and search for DynamoDB
- Click Create table
- Table name: **Inventory**
- Partition key: **Store **(type: String)
- Sort key: **Item** (type: String)
- Leave all other settings as default
- Click Create table

**Step 2: Update Your Lambda Code**
- Go to your existing Lambda function: **ReadFileFromS3**
- Scroll down to the Code section
- Delete the old code
- Paste the new code
- Click Deploy

**Step 3: Upload the New File**
- Go to your S3 bucket
- Click Upload → Add files
- Upload the file named: **lab2_part2_test.txt**
- Click Upload

**Step 4: Set up Lambda Role permissions to access DynamoDB and S3 services**
Attach an IAM role to your lambda function with full access to Dynamodb and S3 Read access.
- Go to the Lambda console
- Click on your function: **ReadFileFromS3**
- Scroll to the Configuration tab → choose Permissions
- Under Execution Role, click on the role name to open IAM service.
- Attach DynamoDB IAM Permissions
- In IAM, go to Permissions
- Click Add permissions → Attach policies
- Search for AmazonDynamoDBFullAccess
- Select it and click Attach policy
- Attach S3 IAM Permissions
- In IAM, go to Permissions
- Click Add permissions → Attach policies
- Search for AmazonS3ReadOnlyAccess
- Select it and click Attach policy
- After attaching the permissions, re-upload your test.txt file to your S3 bucket.
- Go to S3 console
- Click on your bucket : my-inventory-bucket-latefa
- Delete the previous **test.txt file** and re-upload it.

**Step 5: View the Results in DynamoDB**
- Go to DynamoDB → Tables → click on Inventory
- Click Explore table items. **Expected output :** You should see the data from the file appear as new rows in the table

## Part III : Send Alerts When Inventory Is Out of Stock
This third part of the lab is a comprehensive step-by-step guide that will walk you through the steps to send Alerts When Inventory Is Out of Stock. The purpose of this part of the lab is to learn how to  : 
- use DynamoDB Streams to trigger a Lambda function
- check if inventory is out of stock
- send real-time notifications using Amazon SNS

**Step 1: Create an SNS Topic**
- Go to the AWS Console and search for SNS
- Click Create topic
- Choose Standard
- Name: NoStock
- Click Create topic

**Step 2: Subscribe to the Topic**
- Inside the topic, click Create subscription
- Choose Protocol: Email (or SMS if you prefer)
- Enter your email address (or phone number)
- Go to your email inbox and click the confirmation link -> Now you will get a message when stock is 0.

**Step 3: Create a New Lambda Function**
- Go to Lambda and Click Create function
- Click : Author from scratch
- Name: CheckStockAlerts
- Runtime: Python 3.9
- Choose or create a new role with SNS permissions
- Click Create Function
- Paste the code provided
- Click Deploy

**Step 4: Turn on DynamoDB Streams**
- Go to the DynamoDB service
- Click on your table: Inventory
- Go to the Exports and streams tab
- Click on Manage Streams
- Enable stream with: New and old images
- Click Turn on Stream

**Step 5 : Set up Lambda Role permissions to access DynamoDB service**
- Attach an IAM role to your lambda function with full access to Dynamodb access.
- Go to the Lambda console
- Click on your function: CheckStockAlerts
- Scroll to the Configuration tab → choose Permissions
- Under Execution Role, click on the role name to open IAM service.
- Attach DynamoDB IAM Permissions
- In IAM, go to Permissions
- Click Add permissions → Attach policies
- Search for AmazonDynamoDBFullAccess
- Select it and click Attach policy

**Step 6 : Connect DynamoDB to Lambda**
- Go back to your CheckStockAlerts Lambda function
- Scroll to Triggers → Click + Add trigger
- Choose DynamoDB
- Select your table: Inventory
- Set Batch size = 1
- Click Add

**Step 7 : Test It All Together**
- Upload a new test.txt file to your S3 bucket
- Go to your S3 bucket
- Click Upload → Add files
- Upload the file named: lab2_part3_test.txt
- Click Upload

**Excpected output :** The original Lambda function will read the file and insert data into DynamoDB, to view the results in DynamoDB: 
- Go to DynamoDB → Tables → click on Inventory
- Click Explore table items : You should see the data from the file appear as new rows in the table

**Excpected output :** The new Lambda function (CheckStockAlerts) will be triggered. If any item has a Count of 0, you’ll receive a message from SNS. To check the lambda function and SNS subscription logs:
- Go to CloudWatch —> Log groups
- Click on /aws/lambda/CheckStockAlerts


## Summary
This breakdown provides a step-by-step guide to Build a Serverless Inventory System on AWS from triggering a lambda function with an S3 file upload, to storing a Data File in DynamoDB and finally to sending Alerts When Inventory Is Out of Stock. In this lab, we have used multiple AWS services, such as : 

- **Amazon S3** to store the uploaded file
- **AWS Lambda** to run the code automatically, process the file and check if stock is 0.
- **CloudWatch Logs** to show what the code did
- **IAM** to set up the required permissions
- **Amazon DynamoDB** to store the inventory data
- **DynamoDB Streams** to trigger the function when data is added
- **Amazon SNS** to send alert messages to your email or phone

This provided an overview of how those services function and work seamlessly together to build a Serverless Inventory System on the Cloud : 
- **Part I :** From creating the Lambda function that automatically runs whenever a file is uploaded to an S3 bucket. To when the Lambda function will log the event data in order to see it in CloudWatch Logs.
- **Part II :** from reading the CSV file uploaded to S3 to extracting the values (Store, Item, Count) and saving the data to a DynamoDB table called “Inventory”.
- **Part III :** From creating a new Lambda function to setting it to run every time new data is added to the DynamoDB table, checking if any item has a stock of 0 and sending an alert by email or text message using SNS (Amazon Simple Notification Service).


