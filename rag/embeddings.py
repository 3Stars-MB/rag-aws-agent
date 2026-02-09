import boto3
import json
from config.settings import AWS_REGION, EMBEDDING_MODEL_ID

bedrock = boto3.client(
  "bedrock-runtime",
  region_name=AWS_REGION
)

def embed_text(text: str) -> list[float]:
  response = bedrock.invoke_model(
    modelId=EMBEDDING_MODEL_ID,
    body=json.dumps({"inputText": text}),
    contentType="application/json",
    accept="application/json"
  )

  body = json.loads(response["body"].read())
  return body["embedding"]