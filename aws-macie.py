# AWS Macie Sensitive Data Simulator

print("welcome to aws : ")
bucket_name = input("enter the s3 bucket name : ")
data_type = input("enter the data type : ")

if data_type == "credit_card":
    print("sensitive data please protect it in bucket", bucket_name)
else:
    print("everything is going well no need to worry about anything")
