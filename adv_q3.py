import boto3

# Create EC2 client
ec2 = boto3.client("ec2")

# Get all regions
regions = ec2.describe_regions()["Regions"]

regions_with_resources = []

for region in regions:
    region_name = region["RegionName"]
    print(f"Checking region: {region_name}")

    regional_ec2 = boto3.client("ec2", region_name=region_name)

    try:
        response = regional_ec2.describe_instances()

        if response["Reservations"]:
            regions_with_resources.append(region_name)

    except Exception as e:
        print(f"Error in {region_name}: {e}")

print("\nRegions with resources:")

for r in regions_with_resources:
    print(r)