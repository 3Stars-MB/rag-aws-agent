Amazon ECS Fargate is a serverless compute engine for containers.
It removes the need to manage EC2 instances.

Common risks:
- Limited visibility if CloudWatch Logs are not configured
- Over-permissive task IAM roles
- No autoscaling policies

Best practices:
- Use task roles
- Enable CloudWatch logging
- Configure service autoscaling
