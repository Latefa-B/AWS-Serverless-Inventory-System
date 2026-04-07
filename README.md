# Step-by-Step Guide to Build a Serverless Inventory System on AWS 
Building a serverless inventory system on AWS involves creating a fully functional inventory system that processes data, stores it, and sends real-time alerts, without managing any infrastructure or servers. In this lab, I will walk you step-by-step through the process to **build a serverless inventory system using AWS services like S3, Lambda, DynamoDB, and SNS**. I will break down the process in three parts : 

- **Part I : Trigger Lambda with S3 File Upload**
- **Part II : Store File Data in DynamoDB**
- **Part III : Send Alerts When Inventory Is Out of Stock**

## Design of the Application’s Architecture on AWS
<img width="503" height="628" alt="Screenshot 2025-05-08 at 8 06 08 PM" src="https://github.com/user-attachments/assets/5168659e-6a0e-4957-8415-e7d147ed4b69" />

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


**Step 2 : Create a Lambda Function**
- Go to the AWS Console and search for Lambda.
- Click Create function
<img width="1454" height="686" alt="1" src="https://github.com/user-attachments/assets/3f573e54-67ae-4e35-a7af-26576e3ddf2f" />


- Choose Author from scratch
- Set the function name : **ReadFileFromS3**
- Runtime : Python 3.9
<img width="1449" height="647" alt="2" src="https://github.com/user-attachments/assets/9c45e2de-60c3-4d10-86dc-416327bc7179" />


- Permissions : Create a new role with basic Lambda permissions
<img width="1424" height="555" alt="3" src="https://github.com/user-attachments/assets/7de70235-9283-45ce-80fe-430d4dcfb17e" />

- Click Create Function
<img width="1460" height="523" alt="4" src="https://github.com/user-attachments/assets/74f1b684-ef6a-422a-810e-94705af7b44d" />


**Step 3 : Add Code to Lambda**
- Scroll down to the Code Section
- Delete the existent code and paste a new code :
- Click Deploy
<img width="1422" height="588" alt="2" src="https://github.com/user-attachments/assets/19b5b044-1d92-4bde-8a89-05960a83d2b3" />



**Step 4 : Add S3 Trigger to Lambda**
- Scroll to the top and click + Add trigger
- Choose S3
<img width="1454" height="322" alt="1" src="https://github.com/user-attachments/assets/84b7a4bc-c3fe-43e1-a05f-a2beb44a68b9" />


- Select the bucket you created in Step 1
- Under Event type, choose : All object create events
<img width="1442" height="673" alt="2" src="https://github.com/user-attachments/assets/772779db-4816-4e69-8184-52741b31758a" />

<img width="1456" height="694" alt="2" src="https://github.com/user-attachments/assets/db220df6-dafa-49d2-943e-bfde1197e7bc" />

- Check the permissions box in order to give Lambda permission to read from the bucket
<img width="1424" height="256" alt="3" src="https://github.com/user-attachments/assets/26edbfa8-dd5d-4c36-9d93-71c2d5c6b0d3" />


- Click Add
<img width="1452" height="620" alt="4" src="https://github.com/user-attachments/assets/5e6adc0d-b5e2-4b42-8421-a838f905063d" />



**Step 5 : Upload the File**
- Go to your S3 bucket
- Click Upload → Add files
<img width="1461" height="643" alt="1" src="https://github.com/user-attachments/assets/716bfb67-46d8-49fa-8a75-e4f54c502949" />


- Upload the provided file : **test.txt**
<img width="1457" height="490" alt="2" src="https://github.com/user-attachments/assets/37a1d5f9-d84f-44ba-879a-6a99d7760062" />


- Click Upload
<img width="1450" height="681" alt="3" src="https://github.com/user-attachments/assets/8c53eecd-48cb-406d-a117-9053288a8005" />




**Step 6: View Logs in CloudWatch**
- Go to AWS Console and search for CloudWatch
- In the left menu, click Logs → Log groups
<img width="1458" height="540" alt="1" src="https://github.com/user-attachments/assets/3bab8799-6193-40b7-b0f8-2c3eecf94b27" />


- Find and click on this log group :  **/aws/lambda/ReadFileFromS3**
<img width="1447" height="585" alt="2" src="https://github.com/user-attachments/assets/50a06f1f-4f77-4e4c-b0f6-8b41f436440f" />


- Click the latest log stream. **Expected output :** You should see the Lambda output and event data details printed.
<img width="1444" height="710" alt="3" src="https://github.com/user-attachments/assets/ab44b31f-f50a-4408-b203-b16c478a13aa" />

<img width="1447" height="585" alt="4" src="https://github.com/user-attachments/assets/8035f96a-4703-4bdc-994d-c8c5d08d3bda" />



---

## Part II : Store a File Data in DynamoDB

This second part of the lab is a comprehensive step-by-step guide that will walk you through the steps to store a File Data in DynamoDB. The purpose of this part of the lab is to learn how :
- to process CSV files with Lambda
- to store structured data in DynamoDB
- to set up the required permissions
- S3, Lambda, and DynamoDB work together

**Step 1: Create a DynamoDB Table**
- Go to the AWS Console and search for DynamoDB
- Click **Create table**
<img width="1455" height="673" alt="1" src="https://github.com/user-attachments/assets/56ad6ba2-1bd3-4b25-9cd6-c2c55cfe9f9a" />

- Table name: **Inventory**
- Partition key: **Store **(type: String)
- Sort key: **Item** (type: String)

<img width="727" height="603" alt="2" src="https://github.com/user-attachments/assets/acd1afc4-6c52-4e58-be60-0e49972317a2" />

- Leave all other settings as default
<img width="1463" height="710" alt="3" src="https://github.com/user-attachments/assets/56c2fee0-70a4-477a-8a7a-e4b6bda29577" />


- Click Create table
<img width="1455" height="411" alt="4" src="https://github.com/user-attachments/assets/d178006e-34cc-4c64-8f1d-e8dd2e4633e3" />



**Step 2: Update Your Lambda Code**
- Go to your existing Lambda function: **ReadFileFromS3**
<img width="1451" height="318" alt="1" src="https://github.com/user-attachments/assets/d56039b6-c646-4ee1-9505-57bb52df4ea1" />


- Scroll down to the Code section
- Delete the old code
- Paste the new code
<img width="1445" height="739" alt="2" src="https://github.com/user-attachments/assets/9e8f8f56-2243-414e-9d50-57f62079a0d7" />


- Click Deploy
<img width="1423" height="669" alt="3" src="https://github.com/user-attachments/assets/f82084c1-4501-4db1-ad50-14b3609bacef" />


**Step 3: Upload the New File**
- Go to your S3 bucket
<img width="1454" height="487" alt="1" src="https://github.com/user-attachments/assets/72d052be-0499-4b0c-ab90-0ade0d50f130" />

- Click Upload → Add files
- Upload the file named: **lab2_part2_test.txt**
<img width="1434" height="713" alt="2" src="https://github.com/user-attachments/assets/a606cba3-5e59-45e9-b5e7-2ff558444a15" />

- Click Upload
<img width="1435" height="666" alt="3" src="https://github.com/user-attachments/assets/d594e4d9-4330-4604-a874-b654bebf40ac" />


**Step 4: Set up Lambda Role permissions to access DynamoDB and S3 services**
**Attach an IAM role to your lambda function with full access to Dynamodb and S3 Read access.**
- Go to the Lambda console
- Click on your function: **ReadFileFromS3**
<img width="1457" height="346" alt="1" src="https://github.com/user-attachments/assets/b557f1b6-11cd-4fef-96cb-a8abf9a9ea67" />

- Scroll to the Configuration tab → choose Permissions
- Under Execution Role, click on the role name to open IAM service.
<img width="1434" height="713" alt="2" src="https://github.com/user-attachments/assets/6a5f1d07-a039-44e3-af11-eb85ce9472d6" />


**Attach DynamoDB IAM Permissions**
- In IAM, go to Permissions
<img width="1466" height="720" alt="3" src="https://github.com/user-attachments/assets/4031d451-6201-4f5a-850d-48ade63b367a" />

- Click Add permissions → Attach policies
- Search for AmazonDynamoDBFullAccess
- Select it and click Attach policy
<img width="1467" height="704" alt="4" src="https://github.com/user-attachments/assets/da2699a8-a054-40d2-98fa-5c681e0b0989" />

**Attach S3 IAM Permissions**
- In IAM, go to Permissions
- Click Add permissions → Attach policies
- Search for AmazonS3ReadOnlyAccess
- Select it and click Attach policy
<img width="1460" height="675" alt="5" src="https://github.com/user-attachments/assets/999fbcc0-fc64-4005-801a-d865721bd499" />

- After attaching the permissions, re-upload your test.txt file to your S3 bucket.
- Go to S3 console
- Click on your bucket : my-inventory-bucket-latefa
- Delete the previous **test.txt file** and re-upload it.
<img width="1470" height="589" alt="6" src="https://github.com/user-attachments/assets/b3b53dd7-aa97-46c5-8e54-7f6c466d59a7" />


**Step 5: View the Results in DynamoDB**
- Go to DynamoDB → Tables → click on Inventory
<img width="1420" height="635" alt="1" src="https://github.com/user-attachments/assets/9d3dcb13-67c7-4bb0-b38c-d2eb1eaa9519" />

- Click Explore table items. **Expected output :** You should see the data from the file appear as new rows in the table
<img width="1447" height="773" alt="2" src="https://github.com/user-attachments/assets/45b1c2a5-ddd0-434b-896b-9851f46e2f57" />


---

## Part III : Send Alerts When Inventory Is Out of Stock
This third part of the lab is a comprehensive step-by-step guide that will walk you through the steps to send Alerts When Inventory Is Out of Stock. The purpose of this part of the lab is to learn how to  : 
- use DynamoDB Streams to trigger a Lambda function
- check if inventory is out of stock
- send real-time notifications using Amazon SNS

**Step 1: Create an SNS Topic**
- Go to the AWS Console and search for SNS
<img width="1445" height="604" alt="1" src="https://github.com/user-attachments/assets/89aa4e28-333d-463a-b657-4126ab3e21f9" />

- Click Create topic
- Choose Standard
- Name: **NoStock**
<img width="1238" height="457" alt="2" src="https://github.com/user-attachments/assets/9628743a-db4c-4aae-9b62-7d61afb8a4e4" />
<img width="1430" height="452" alt="`3`" src="https://github.com/user-attachments/assets/bdb0ba56-93e8-4728-b695-6aa4c45f0638" />

- Click Create topic
<img width="1447" height="551" alt="4" src="https://github.com/user-attachments/assets/a72f7f08-b5df-44e2-aca2-8376a66f1e2e" />


**Step 2: Subscribe to the Topic**
- Inside the topic, click Create subscription
- Choose Protocol: Email (or SMS if you prefer)
- Enter your email address (or phone number)
<img width="1449" height="773" alt="1" src="https://github.com/user-attachments/assets/9ef57d5f-0d7c-454c-9f44-8c3eb2f6a5c5" />

- Go to your email inbox and click the confirmation link -> Now you will get a message when stock is 0.
<img width="798" height="312" alt="2" src="https://github.com/user-attachments/assets/dcea14b2-299b-49c2-ab0c-cc6ece13535b" />


**Step 3: Create a New Lambda Function**
- Go to Lambda and Click Create function
<img width="1452" height="310" alt="1" src="https://github.com/user-attachments/assets/d9346192-9829-44e9-9caa-42bf50634997" />

- Click : Author from scratch
- Name: CheckStockAlerts
- Runtime: Python 3.9
<img width="1466" height="687" alt="2" src="https://github.com/user-attachments/assets/596e595c-be06-4563-9f0e-cde654334670" />

- Choose or create a new role with SNS permissions
<img width="1422" height="558" alt="3" src="https://github.com/user-attachments/assets/5c73eb1c-c4dc-4fe1-9a06-89ec4bf938ab" />

- Click Create Function
<img width="1462" height="596" alt="4" src="https://github.com/user-attachments/assets/e2f30421-f29d-454b-8cf3-3439dd2ea965" />

- Paste the code provided
<img width="707" height="718" alt="5" src="https://github.com/user-attachments/assets/69a65c52-6fb0-47af-bd39-9663f6fa2a3e" />

- Click Deploy
<img width="1466" height="715" alt="6" src="https://github.com/user-attachments/assets/4c0d6ed8-a896-4eed-a51f-5a400631e56a" />



**Step 4: Turn on DynamoDB Streams**
- Go to the DynamoDB service
- Click on your table: **Inventory**
<img width="1466" height="341" alt="1" src="https://github.com/user-attachments/assets/0d9128d7-3a99-453f-90de-44b22e1e30b9" />

- Go to the Exports and streams tab
- Click on **Manage Streams**
<img width="1421" height="659" alt="2" src="https://github.com/user-attachments/assets/db609209-ea8c-4897-9724-b06b075d2eef" />

- Enable stream with: New and old images
<img width="1426" height="521" alt="3" src="https://github.com/user-attachments/assets/e53e1164-192c-4067-828c-7fff250c4037" />
- Click **Turn on Stream**

<img width="1446" height="481" alt="4" src="https://github.com/user-attachments/assets/ed5d691d-3645-4074-8d8a-cab1c3625b87" />



**Step 5 : Set up Lambda Role permissions to access DynamoDB service**
- Attach an IAM role to your lambda function with full access to Dynamodb access.
- Go to the Lambda console
- Click on your function: **CheckStockAlerts**
<img width="1446" height="320" alt="1" src="https://github.com/user-attachments/assets/25a63997-3e8d-4d3b-8237-d83ba80f9a3e" />

- Scroll to the Configuration tab → choose Permissions
- Under Execution Role, click on the role name to open IAM service.
<img width="1427" height="722" alt="2" src="https://github.com/user-attachments/assets/236ff74e-17ab-4cc6-b37c-7c67c5f76639" />

- Attach DynamoDB IAM Permissions
- In IAM, go to Permissions
- Click Add permissions → Attach policies
<img width="1440" height="668" alt="3" src="https://github.com/user-attachments/assets/9eee41b7-f5f8-4f32-ab0c-0e6d6af56e73" />

- Search for AmazonDynamoDBFullAccess
- Select it and click Attach policy
<img width="1448" height="581" alt="4" src="https://github.com/user-attachments/assets/6a9e5848-1ca8-4019-9712-092b9e320343" />


**Step 6 : Connect DynamoDB to Lambda**
- Go back to your **CheckStockAlerts** Lambda function
<img width="1451" height="349" alt="1" src="https://github.com/user-attachments/assets/b729dda0-ebdc-4f2f-9971-7b8d70dc464b" />

- Scroll to Triggers → Click + Add trigger
<img width="1439" height="453" alt="2" src="https://github.com/user-attachments/assets/c8d4dab7-7caf-42af-910d-a6a75ee5a71d" />

- Choose DynamoDB
- Select your table: Inventory
- Set Batch size = 1
<img width="1095" height="669" alt="3" src="https://github.com/user-attachments/assets/e43cc880-ffaa-4c85-934e-bba1270d5f8d" />

- Click Add
<img width="1438" height="549" alt="4" src="https://github.com/user-attachments/assets/e5ca5f33-6c07-4ca6-b091-044a3594960f" />


**Step 7 : Test It All Together**
**Upload a new test.txt file to your S3 bucket**
- Go to your S3 bucket
<img width="1453" height="596" alt="1" src="https://github.com/user-attachments/assets/9e7f913c-da34-4e19-927d-36f25154eb67" />

- Click Upload → Add files
- Upload the file named: **lab2_part3_test.txt**
<img width="1430" height="739" alt="2" src="https://github.com/user-attachments/assets/018cd2fb-1891-4e84-8efc-631a9976d32c" />

- Click Upload
<img width="1449" height="665" alt="3" src="https://github.com/user-attachments/assets/2c6b08d7-64d9-4fe9-a17e-97c8cae20c80" />



The original Lambda function will read the file and insert data into DynamoDB, to view the results in DynamoDB: 
- Go to **DynamoDB** → **Tables** → click on **Inventory**
<img width="1455" height="352" alt="4" src="https://github.com/user-attachments/assets/25f00fdc-81ba-4890-a0cd-304280db802e" />

- Click **Explore table items** : You should see the data from the file appear as new rows in the table
<img width="1450" height="712" alt="5" src="https://github.com/user-attachments/assets/a97fc579-aa7e-4c4c-970d-224ca9d4aea2" />

The new Lambda function **(CheckStockAlerts)** will be triggered. If any item has a Count of 0, you’ll receive a message from SNS. To check the lambda function and SNS subscription logs:
- Go to **CloudWatch **—> **Log groups**
- Click on **/aws/lambda/CheckStockAlerts**
<img width="1448" height="373" alt="6" src="https://github.com/user-attachments/assets/40cb38c3-172b-4576-9aa3-d7a723fd432f" />
<img width="1439" height="682" alt="7" src="https://github.com/user-attachments/assets/33fc4865-cc9a-4705-86b3-add327063a17" />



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


