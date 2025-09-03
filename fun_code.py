import boto3
import json
from botocore.exceptions import ClientError

# Function to invoke LLaMA 3 model
def invoke_llama3(prompt_text, region="us-east-1", model_id="meta.llama3-70b-instruct-v1:0"):
    # Create Bedrock Runtime client
    client = boto3.client("bedrock-runtime", region_name=region)

    # Format native request payload
    native_request = {
        "prompt": prompt_text,
        "max_gen_len": 512,
        "temperature": 0.5,
    }

    try:
        response = client.invoke_model(
            modelId=model_id,
            body=json.dumps(native_request),
            contentType="application/json",
            accept="application/json"
        )
    except (ClientError, Exception) as e:
        print(f"ERROR: Can't invoke '{model_id}'. Reason: {e}")
        return None

    # Parse and return the response
    model_response = json.loads(response["body"].read())
    return model_response.get("generation", "")

# Example usage
if __name__ == "__main__":
    prompt = "What is artificial intelligence?"
    result = invoke_llama3(prompt)
    print("Response:\n", result)
