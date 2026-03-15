import boto3
from datetime import datetime, timedelta

ec2 = boto3.client("ec2")
rds = boto3.client("rds")
lambda_client = boto3.client("lambda")
s3 = boto3.client("s3")
cloudwatch = boto3.client("cloudwatch")

now = datetime.utcnow()
start_30 = now - timedelta(days=30)
start_7 = now - timedelta(days=7)

print("\n===== COST OPTIMIZATION REPORT =====\n")


# 1. EC2 Instances with Low CPU Utilization


print("Low CPU EC2 Instances (<10% avg last 30 days):")

instances = ec2.describe_instances()

for reservation in instances["Reservations"]:
    for instance in reservation["Instances"]:
        instance_id = instance["InstanceId"]

        metrics = cloudwatch.get_metric_statistics(
            Namespace="AWS/EC2",
            MetricName="CPUUtilization",
            Dimensions=[{"Name": "InstanceId", "Value": instance_id}],
            StartTime=start_30,
            EndTime=now,
            Period=86400,
            Statistics=["Average"]
        )

        datapoints = metrics["Datapoints"]

        if datapoints:
            avg_cpu = sum(d["Average"] for d in datapoints) / len(datapoints)

            if avg_cpu < 10:
                print(f"EC2 Instance: {instance_id} | Avg CPU: {avg_cpu:.2f}%")


# 2. Idle RDS Instances (No connections)


print("\nIdle RDS Instances (no connections in 7 days):")

dbs = rds.describe_db_instances()["DBInstances"]

for db in dbs:
    db_id = db["DBInstanceIdentifier"]

    metrics = cloudwatch.get_metric_statistics(
        Namespace="AWS/RDS",
        MetricName="DatabaseConnections",
        Dimensions=[{"Name": "DBInstanceIdentifier", "Value": db_id}],
        StartTime=start_7,
        EndTime=now,
        Period=86400,
        Statistics=["Average"]
    )

    datapoints = metrics["Datapoints"]

    if datapoints:
        avg_conn = sum(d["Average"] for d in datapoints) / len(datapoints)

        if avg_conn == 0:
            print(f"Idle RDS Instance: {db_id}")


# 3. Lambda Functions Not Invoked


print("\nUnused Lambda Functions (no invocations in 30 days):")

functions = lambda_client.list_functions()["Functions"]

for func in functions:
    func_name = func["FunctionName"]

    metrics = cloudwatch.get_metric_statistics(
        Namespace="AWS/Lambda",
        MetricName="Invocations",
        Dimensions=[{"Name": "FunctionName", "Value": func_name}],
        StartTime=start_30,
        EndTime=now,
        Period=86400,
        Statistics=["Sum"]
    )

    datapoints = metrics["Datapoints"]

    total_invocations = sum(d["Sum"] for d in datapoints) if datapoints else 0

    if total_invocations == 0:
        print(f"Unused Lambda: {func_name}")


# 4. Unused S3 Buckets


print("\nUnused S3 Buckets (empty buckets):")

buckets = s3.list_buckets()["Buckets"]

for bucket in buckets:
    bucket_name = bucket["Name"]

    objects = s3.list_objects_v2(Bucket=bucket_name)

    if "Contents" not in objects:
        print(f"Empty Bucket: {bucket_name}")

print("\n===== END OF REPORT =====")