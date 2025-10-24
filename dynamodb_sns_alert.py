import json
import boto3
sns = boto3.client('sns')
# Replace this with your actual SNS Topic ARN
TOPIC_ARN = "arn:aws:sns:us-east-1:123456789012:InventoryAlertsTopic"
def lambda_handler(event, context):
    print("✅ Lambda triggered by DynamoDB stream")
    for record in event['Records']:
        if record['eventName'] == 'INSERT':
            try:
                item = record['dynamodb']['NewImage']
                count = int(item['Count']['N'])
                if count == 0:
                    store = item['Store']['S']
                    product = item['Item']['S']
                    message = f"🚨 Alert: {store} is out of stock of {product}"
                    print(f"📣 Sending SNS alert: {message}")
                    sns.publish(
                        TopicArn=TOPIC_ARN,
                        Subject="Inventory Stock Alert",
                        Message=message
                    )
            except Exception as e:
                print(f"❌ Error processing record: {str(e)}")
    return {'statusCode': 200, 'body': 'Stream processed'}
