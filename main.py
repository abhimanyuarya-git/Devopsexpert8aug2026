"""
Insert 10 sample items into the 'learnbaydynamodb' DynamoDB table.

Table schema (from console):
  - UserName  : Partition key (String)
  - OrderID   : Sort key (String)
  - ProductID : String
  - Category  : String
  - Price     : String  (kept as String to match the console's attribute type)
  - NewCustomer : Boolean
  - CustomerID  : String
  - Date        : String

Prerequisites:
  pip install boto3
  AWS credentials configured (aws configure / IAM role / env vars)

Usage:
  python insert_dynamodb_items.py
"""

import boto3
from botocore.exceptions import ClientError

TABLE_NAME = "learnbaydynamodb"
REGION = "ap-south-1"  # <-- change to your table's region if different

# 10 sample entries
ITEMS = [
    {"UserName": "John",   "OrderID": "343", "ProductID": "P1001", "Category": "Electronics", "Price": "1299", "NewCustomer": True,  "CustomerID": "C001", "Date": "2026-07-01"},
    {"UserName": "Aman",   "OrderID": "344", "ProductID": "P1002", "Category": "Books",       "Price": "499",  "NewCustomer": False, "CustomerID": "C002", "Date": "2026-07-02"},
    {"UserName": "Priya",  "OrderID": "345", "ProductID": "P1003", "Category": "Clothing",    "Price": "899",  "NewCustomer": True,  "CustomerID": "C003", "Date": "2026-07-03"},
    {"UserName": "Rahul",  "OrderID": "346", "ProductID": "P1004", "Category": "Electronics", "Price": "2599", "NewCustomer": False, "CustomerID": "C004", "Date": "2026-07-05"},
    {"UserName": "Sneha",  "OrderID": "347", "ProductID": "P1005", "Category": "Grocery",     "Price": "350",  "NewCustomer": True,  "CustomerID": "C005", "Date": "2026-07-08"},
    {"UserName": "Vikram", "OrderID": "348", "ProductID": "P1006", "Category": "Sports",      "Price": "1450", "NewCustomer": False, "CustomerID": "C006", "Date": "2026-07-10"},
    {"UserName": "Neha",   "OrderID": "349", "ProductID": "P1007", "Category": "Beauty",      "Price": "620",  "NewCustomer": True,  "CustomerID": "C007", "Date": "2026-07-12"},
    {"UserName": "Arjun",  "OrderID": "350", "ProductID": "P1008", "Category": "Toys",        "Price": "799",  "NewCustomer": False, "CustomerID": "C008", "Date": "2026-07-15"},
    {"UserName": "Kavita", "OrderID": "351", "ProductID": "P1009", "Category": "Furniture",   "Price": "5499", "NewCustomer": True,  "CustomerID": "C009", "Date": "2026-07-18"},
    {"UserName": "John",   "OrderID": "352", "ProductID": "P1010", "Category": "Electronics", "Price": "999",  "NewCustomer": False, "CustomerID": "C001", "Date": "2026-07-20"},
]


dynamodb = boto3.resource("dynamodb", region_name=REGION, verify=False)
table = dynamodb.Table(TABLE_NAME)


def insert_items():
    try:
        with table.batch_writer() as batch:
            for item in ITEMS:
                batch.put_item(Item=item)
                print(f"Queued: UserName={item['UserName']}, OrderID={item['OrderID']}")
        print(f"\n✅ Successfully inserted {len(ITEMS)} items into '{TABLE_NAME}'.")
    except ClientError as e:
        print(f"❌ AWS error: {e.response['Error']['Code']} - {e.response['Error']['Message']}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")


def verify_count():
    response = table.scan(Select="COUNT")
    print(f"Total items in table now: {response['Count']}")


if __name__ == "__main__":
    insert_items()
    verify_count()


#testing git commands
# increase commits