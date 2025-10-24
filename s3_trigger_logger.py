import json
import boto3

def lambda_handler(event, context):
    print("This Lambda was triggered by S3!")
    print("Event Info:")
    print(json.dumps(event))
    return {
        'statusCode': 200,
        'body': json.dumps('File upload trigger works!')
    }

