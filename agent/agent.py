import os
from strands import Agent
from strands.models.bedrock import BedrockModel
from config.settings import AWS_REGION, LLM_MODEL_ID
from agent.prompts import SYSTEM_PROMPT
from tools.aws_services import describe_aws_service
from tools.validation import validate_architecture_text

def create_agent():
  os.environ['AWS_DEFAULT_REGION'] = AWS_REGION
  
  model = BedrockModel(
    model_id=LLM_MODEL_ID
  )

  return Agent(
    model=model,
    tools=[
      describe_aws_service,
      validate_architecture_text
    ],
    system_prompt=SYSTEM_PROMPT
  )

