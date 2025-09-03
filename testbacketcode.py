import boto3
from botocore.exceptions import ClientError

# ✅ Correct bucket name
BUCKET_NAME = "backet14345"
OBJECT_KEY = "test-file.txt"  # You can change the file name
REGION = "us-east-1"

# ✅ S3 client in the correct region
s3 = boto3.client("s3", region_name=REGION)

try:
    # Upload test content
    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=OBJECT_KEY,
        Body="Hello from LLaMA 3 via Bedrock!",
        ContentType="text/plain"
    )
    print(f"✅ Upload Success: s3://{BUCKET_NAME}/{OBJECT_KEY}")
except ClientError as e:
    print("❌ Upload failed:", e)
