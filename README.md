# RAG AWS Agent

A Retrieval-Augmented Generation (RAG) agent built with AWS Bedrock that provides accurate AWS architecture guidance based on internal documentation.

## Features

- 🤖 Powered by Claude 3.5 Sonnet via AWS Bedrock
- 📚 RAG-based knowledge retrieval using FAISS
- 🔍 AWS service documentation lookup
- ✅ Architecture validation against best practices
- 🚫 Never hallucinates - only uses retrieved context

## Prerequisites

- Python 3.9+
- AWS Account with Bedrock access
- AWS CLI configured

## AWS Configuration

### 1. Configure AWS Credentials

Set up your AWS credentials using one of these methods:

**Option A: AWS CLI**
```bash
aws configure
```

**Option B: Environment Variables**
```bash
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=us-east-1
```

**Option C: IAM Role** (recommended for EC2/ECS)
- Attach an IAM role with Bedrock permissions to your compute resource

### 2. Enable Bedrock Models

1. Go to AWS Console → Bedrock → Model access
2. Request access to:
   - **Claude 3.5 Sonnet** (`anthropic.claude-3-5-sonnet-20240620-v1:0`)
   - **Titan Embeddings G1** (`amazon.titan-embed-g1-text-02`)
3. Wait for approval (usually instant)

### 3. Required IAM Permissions

Ensure your IAM user/role has these permissions:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "bedrock:InvokeModel"
      ],
      "Resource": [
        "arn:aws:bedrock:*::foundation-model/anthropic.claude-3-5-sonnet-20240620-v1:0",
        "arn:aws:bedrock:*::foundation-model/amazon.titan-embed-g1-text-02"
      ]
    }
  ]
}
```

## Environment Setup

### 1. Configure Settings

Copy `.env.example` to `.env` and customize:

```bash
cp .env.example .env
```

Edit `.env` file:

```bash
AWS_REGION=us-east-1
LLM_MODEL_ID=anthropic.claude-3-5-sonnet-20240620-v1:0
EMBEDDING_MODEL_ID=amazon.titan-embed-g1-text-02
VECTOR_DIMENSION=1536
```
> ⚠️ If changing embedding model, update `VECTOR_DIMENSION` accordingly



### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install strands-agents boto3 faiss-cpu numpy python-dotenv
```

## Usage

### 1. Ingest Knowledge Base

Add your AWS documentation to `data/raw/` as markdown files, then run:

```bash
python run_ingest.py
```

The script will automatically:
- Discover all `.md` files in `data/raw/`
- Generate embeddings using Bedrock
- Store processed data in `data/processed/knowledge.json`

**Example: Add new content**
```bash
# Add your markdown files
echo "# Lambda Best Practices..." > data/raw/lambda_best_practices.md
echo "# S3 Security Guide..." > data/raw/s3_security.md

# Run ingestion (automatically processes all .md files)
python run_ingest.py
```

### 2. Run the Agent

```bash
python main.py
```

**Example interaction:**
```
AWS RAG Agent started.
Type 'exit' to quit.

>>> What are the risks of using ECS Fargate?
[Agent retrieves context and responds with documented risks]

>>> How should I configure autoscaling?
[Agent provides best practices from knowledge base]

>>> exit
Exiting agent. Bye!
```

## Knowledge Base

This initial release includes documentation for:

### Amazon ECS Fargate
- **Overview**: Serverless compute engine for containers
- **Common Risks**:
  - Limited visibility without CloudWatch Logs
  - Over-permissive task IAM roles
  - Missing autoscaling policies
- **Best Practices**:
  - Use task roles for least privilege access
  - Enable CloudWatch logging for observability
  - Configure service autoscaling for resilience

**Expand the knowledge base** by adding more markdown files to `data/raw/` and running `python run_ingest.py`.

## Limitations & Scale

This implementation uses in-memory FAISS, which has practical limits:

### Current Capacity
- ✅ **Up to 100 documents**: Optimal performance
- ⚠️ **100-1,000 documents**: Works, but consider chunking large documents
- ❌ **1,000+ documents**: Migrate to Bedrock Knowledge Bases

### Technical Constraints
- **Memory**: All embeddings loaded into RAM (~6KB per document)
- **File size**: `knowledge.json` should stay under 50MB for fast loading
- **Document size**: Titan Embeddings max input is 8,192 tokens (~6,000 words)
- **API limits**: Bedrock Titan has 100 requests/minute rate limit

### Scaling Recommendations
1. **Chunk large documents** into smaller sections (recommended: <2,000 words each)
2. **Monitor performance** as knowledge base grows
3. **Migrate to Bedrock Knowledge Bases** when exceeding 1,000 documents for:
   - Automatic chunking and optimization
   - Vector database (OpenSearch/Aurora)
   - No memory constraints
   - Support for millions of documents

## Project Structure

```
rag-aws-agent/
├── agent/
│   ├── agent.py          # Agent configuration
│   └── prompts.py        # System prompts
├── config/
│   └── settings.py       # Configuration settings
├── data/
│   ├── raw/              # Source documentation (markdown)
│   └── processed/        # Embedded knowledge base (JSON)
├── rag/
│   ├── embeddings.py     # Bedrock embedding calls
│   ├── ingest.py         # Document processing
│   └── retriever.py      # FAISS vector search
├── tools/
│   ├── aws_services.py   # Service lookup tool
│   └── validation.py     # Architecture validation tool
├── main.py               # CLI interface
├── run_ingest.py         # Ingestion script
└── requirements.txt      # Dependencies
```

## Next Steps

### Deploy to AWS Bedrock Agents

Transform this into a managed AWS Bedrock Agent:

1. **Create Action Group**
   - Package tools as Lambda functions
   - Define OpenAPI schema for tool interfaces

2. **Upload Knowledge Base**
   - Use Amazon Bedrock Knowledge Bases (managed RAG)
   - Supports S3 → OpenSearch Serverless/Aurora
   - No need to manage FAISS manually

3. **Create Bedrock Agent**
   ```bash
   aws bedrock-agent create-agent \
     --agent-name aws-architecture-agent \
     --foundation-model anthropic.claude-3-5-sonnet-20240620-v1:0 \
     --instruction "You are an AWS Architecture Agent..."
   ```

4. **Benefits of Bedrock Agents**
   - ✅ Fully managed infrastructure
   - ✅ Built-in knowledge base management
   - ✅ Automatic prompt optimization
   - ✅ Integration with Lambda, API Gateway
   - ✅ Session management & memory

5. **Migration Path**
   - Convert `tools/` → Lambda functions
   - Migrate `data/` → S3 + Bedrock Knowledge Base
   - Replace `agent.py` → Bedrock Agent configuration
   - Deploy via CDK/CloudFormation

**Resources:**
- [Bedrock Agents Documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html)
- [Bedrock Knowledge Bases](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html)

## Troubleshooting

**Issue: "Could not connect to Bedrock"**
- Verify AWS credentials: `aws sts get-caller-identity`
- Check region in `.env` file
- Ensure Bedrock models are enabled

**Issue: "Model access denied"**
- Request model access in Bedrock console
- Verify IAM permissions

**Issue: "FAISS index error"**
- Ensure `data/processed/knowledge.json` exists
- Run `python run_ingest.py` first

## License

MIT
