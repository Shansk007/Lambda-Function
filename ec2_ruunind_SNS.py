import boto3

def lambda_handler(event, context):

    ec2 = boto3.client('ec2', region_name='us-east-1')
    sns = boto3.client('sns')

    topic_arn = "arn:aws:sns:us-east-1:416851286705:ec2-running"

    response = ec2.describe_instances()

    message = ""

    for reservation in response['Reservations']:
        for instance in reservation['Instances']:

            instance_id = instance['InstanceId']
            state = instance['State']['Name']

            message += f"Instance: {instance_id} | State: {state}\n"

    sns.publish(
        TopicArn=topic_arn,
        Subject="EC2 Instance Alert",
        Message=message
    )

    return {
        "statusCode": 200,
        "body": "Email Alert Sent"
    }