import boto3
import json
from botocore.exceptions import ClientError
from datetime import datetime

# ----- CONFIGURATION -----
REGION = "us-east-1"
MODEL_ID = "meta.llama3-70b-instruct-v1:0"
MAX_GEN_LEN = 512
TEMPERATURE = 0.5

S3_BUCKET = "backet14345"  # ✅ Your actual bucket name
S3_KEY_PREFIX = "llama3-responses/"  # Optional folder inside bucket

# ----- FUNCTION TO INVOKE LLaMA 3 MODEL -----
def invoke_llama3(prompt):
    client = boto3.client("bedrock-runtime", region_name=REGION)

    payload = {
        "prompt": prompt,
        "max_gen_len": MAX_GEN_LEN,
        "temperature": TEMPERATURE
    }

    try:
        response = client.invoke_model(
            modelId=MODEL_ID,
            body=json.dumps(payload),
            contentType="application/json",
            accept="application/json"
        )
    except (ClientError, Exception) as e:
        print(f"ERROR: Failed to invoke model '{MODEL_ID}': {e}")
        return None

    response_body = json.loads(response["body"].read())
    return response_body.get("generation", "")

# ----- FUNCTION TO STORE RESPONSE TO S3 -----
def upload_to_s3(content, bucket, key):  # ✅ Renamed 'bucket14345' to 'bucket'
    s3 = boto3.client("s3", region_name=REGION)

    try:
        s3.put_object(
            Bucket=bucket,
            Key=key,
            Body=content.encode("utf-8"),
            ContentType="text/plain"
        )
        print(f"✅ Response saved to S3: s3://{bucket}/{key}")
    except ClientError as e:
        print(f"❌ ERROR uploading to S3: {e}")

# ----- MAIN -----
if __name__ == "__main__":
    prompt = "What is Amazon Bedrock?"
    result = invoke_llama3(prompt)
    
    if result:
        print("Response:\n", result)

        # Create a unique filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        s3_key = f"{S3_KEY_PREFIX}response-{timestamp}.txt"

        # Upload response to S3
        upload_to_s3(result, S3_BUCKET, s3_key)
    else:
        print("No response from model.")
