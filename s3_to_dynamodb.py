import boto3
import csv
import os
import urllib.parse

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Inventory')

def lambda_handler(event, context):
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = urllib.parse.unquote_plus(event['Records'][0]['s3']['object']['key'])

    s3 = boto3.client('s3')
    response = s3.get_object(Bucket=bucket, Key=key)
    lines = response['Body'].read().decode('utf-8').splitlines()
    reader = csv.DictReader(lines)

    for row in reader:
        table.put_item(Item={
            'Store': row['Store'],
            'Item': row['Item'],
            'Count': int(row['Count'])
        })

    return {'statusCode': 200, 'body': 'File processed successfully'}
