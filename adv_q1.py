import boto3
import csv

# Create EC2 client
ec2 = boto3.client('ec2')

# Get all regions
regions = ec2.describe_regions()['Regions']

data = []

for region in regions:
    region_name = region['RegionName']
    print(f"Checking region: {region_name}")

    regional_ec2 = boto3.client('ec2', region_name=region_name)

    instance_types = set()
    next_token = None

    while True:
        if next_token:
            response = regional_ec2.describe_instance_types(NextToken=next_token)
        else:
            response = regional_ec2.describe_instance_types()

        for instance in response['InstanceTypes']:
            instance_types.add(instance['InstanceType'])

        next_token = response.get('NextToken')
        if not next_token:
            break

    for instance in instance_types:
        data.append([region_name, instance])

# Write to CSV
with open('ec2_instance_types.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['region', 'instance_type'])
    writer.writerows(data)

print("CSV file created: ec2_instance_types.csv")