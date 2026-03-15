import boto3
from botocore.exceptions import ClientError

def creates3bucket(s3_client,bucket_name):
    try:
        s3_client.create_bucket(
            Bucket=bucket_name
            # CreateBucketConfiguration={
            #     'LocationConstraint':'us-east-1'
            # }
            )
        print(f"Bucket '{bucket_name}' created successfully.")
    except ClientError as e:
        print(f"Error creating bucket: {e}")

def upload_object(s3_client, bucket_name, object_name, file_path):
    try:        
        s3_client.upload_file(file_path, bucket_name, object_name)
        print(f"Object '{object_name}' uploaded successfully to bucket '{bucket_name}'.")
    except ClientError as e:
        print(f"Error uploading object: {e}") 

def delete_object(s3_client,bucket_name, object_name):
    try:
        s3_client.delete_object(Bucket=bucket_name, Key=object_name)
        print(f"Object '{object_name}' deleted successfully from bucket '{bucket_name}'.")
    except ClientError as e:
        print(f"Error deleting object: {e}")

def delete_bucket(s3_client, bucket_name):
    try:
        s3_client.delete_bucket(Bucket=bucket_name)
        print(f"Bucket '{bucket_name}' deleted successfully.")
    except ClientError as e:
        print(f"Error deleting bucket: {e}")


if __name__ == "__main__":
    bucket_name = "soumya-1048123445"
    object_name = "mybucket/helloo.py"
    file_path = "helloo.py"
    
    s3_client = boto3.client('s3', region_name = 'us-east-1')

    creates3bucket(s3_client,bucket_name)
    upload_object(s3_client, bucket_name, object_name, file_path)
    # delete_object(s3_client,bucket_name, object_name)
    # delete_bucket(s3_client, bucket_name)