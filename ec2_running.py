import boto3

def lambda_handler(event, context):

    # Connect to EC2 in us-east-1 region
    ec2 = boto3.client('ec2', region_name='us-east-1')

    response = ec2.describe_instances()

    instances = []

    for reservation in response['Reservations']:
        for instance in reservation['Instances']:

            instance_id = instance['InstanceId']
            state = instance['State']['Name']
            name = "No-Name"

            # Get Name Tag
            if 'Tags' in instance:
                for tag in instance['Tags']:
                    if tag['Key'] == 'Name':
                        name = tag['Value']

            instances.append({
                "InstanceId": instance_id,
                "Name": name,
                "State": state
            })

    print("Region: us-east-1")
    print("Total Instances:", len(instances))

    for i in instances:
        print(f"InstanceId: {i['InstanceId']} | Name: {i['Name']} | State: {i['State']}")

    return {
        "Region": "us-east-1",
        "TotalInstances": len(instances),
        "Instances": instances
    }