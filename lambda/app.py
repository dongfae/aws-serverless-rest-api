import json
import boto3
import uuid

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ItemsTable')

def lambda_handler(event, context):
    if event['httpMethod'] == 'POST':
        item_id = str(uuid.uuid4())
        body = json.loads(event['body'])

        table.put_item(
            Item={
                'id': item_id,
                'name': body.get('name')
            }
        )

        return {
            'statusCode': 201,
            'body': json.dumps({'id': item_id})
        }

    if event['httpMethod'] == 'GET':
        item_id = event['queryStringParameters']['id']

        response = table.get_item(Key={'id': item_id})

        return {
            'statusCode': 200,
            'body': json.dumps(response.get('Item'))
        }
