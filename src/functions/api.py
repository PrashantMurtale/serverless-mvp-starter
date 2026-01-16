import json
import boto3
import os
import uuid
from decimal import Decimal

# Initialize DynamoDB client
dynamodb = boto3.resource('dynamodb')
table_name = os.environ.get('DYNAMODB_TABLE')
table = dynamodb.Table(table_name)

# Helper config to handle Decimal serialization
class DecimalEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Decimal):
            return float(obj)
        return super(DecimalEncoder, self).default(obj)

def lambda_handler(event, context):
    print("Received event:", json.dumps(event))
    
    http_method = event.get('httpMethod')
    path = event.get('path')
    
    try:
        if http_method == 'GET':
            if path == '/items':
                return get_all_items()
            else:
                item_id = path.split('/')[-1]
                return get_item(item_id)
                
        elif http_method == 'POST':
            body = json.loads(event.get('body'))
            return create_item(body)
            
        elif http_method == 'DELETE':
            item_id = path.split('/')[-1]
            return delete_item(item_id)
            
        else:
            return build_response(405, {'message': f'Method {http_method} not allowed'})
            
    except Exception as e:
        print(f"Error: {str(e)}")
        return build_response(500, {'message': 'Internal Server Error', 'error': str(e)})

def get_all_items():
    response = table.scan()
    items = response.get('Items', [])
    return build_response(200, items)

def get_item(item_id):
    response = table.get_item(Key={'id': item_id})
    if 'Item' in response:
        return build_response(200, response['Item'])
    return build_response(404, {'message': 'Item not found'})

def create_item(body):
    item_id = str(uuid.uuid4())
    item = {
        'id': item_id,
        'name': body.get('name'),
        'description': body.get('description', ''),
        'price': Decimal(str(body.get('price', 0)))
    }
    table.put_item(Item=item)
    return build_response(201, item)

def delete_item(item_id):
    table.delete_item(Key={'id': item_id})
    return build_response(200, {'message': 'Item deleted'})

def build_response(status_code, body):
    return {
        'statusCode': status_code,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*' # CORS support
        },
        'body': json.dumps(body, cls=DecimalEncoder)
    }
