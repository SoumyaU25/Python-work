import boto3
import csv

iam = boto3.client("iam")
ec2 = boto3.client("ec2")


# 1. Check IAM Roles with AdministratorAccess


roles = iam.list_roles()["Roles"]

with open("iam_roles_admin_access.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["IAMRoleName", "PolicyName"])

    for role in roles:
        role_name = role["RoleName"]

        attached_policies = iam.list_attached_role_policies(RoleName=role_name)

        for policy in attached_policies["AttachedPolicies"]:
            if policy["PolicyName"] == "AdministratorAccess":
                writer.writerow([role_name, policy["PolicyName"]])


# 2. Check IAM Users MFA Status


users = iam.list_users()["Users"]

with open("iam_users_mfa_status.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["IAMUserName", "MFAEnabled"])

    for user in users:
        user_name = user["UserName"]

        mfa_devices = iam.list_mfa_devices(UserName=user_name)["MFADevices"]

        mfa_enabled = True if mfa_devices else False

        writer.writerow([user_name, mfa_enabled])


# 3. Security Groups with Public Access


security_groups = ec2.describe_security_groups()["SecurityGroups"]

with open("security_groups_public_access.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["SGName", "Port", "AllowedIP"])

    for sg in security_groups:
        sg_name = sg["GroupName"]

        for permission in sg["IpPermissions"]:
            port = permission.get("FromPort")

            if port in [22, 80, 443]:
                for ip_range in permission.get("IpRanges", []):
                    if ip_range["CidrIp"] == "0.0.0.0/0":
                        writer.writerow([sg_name, port, "0.0.0.0/0"])

# 4. Unused EC2 Key Pairs


keypairs = ec2.describe_key_pairs()["KeyPairs"]
instances = ec2.describe_instances()["Reservations"]

used_keys = set()

for reservation in instances:
    for instance in reservation["Instances"]:
        if "KeyName" in instance:
            used_keys.add(instance["KeyName"])

with open("unused_keypairs.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["KeyPairName"])

    for key in keypairs:
        key_name = key["KeyName"]

        if key_name not in used_keys:
            writer.writerow([key_name])

print("Security audit completed. CSV reports generated.")