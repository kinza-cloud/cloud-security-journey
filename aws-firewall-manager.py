# AWS Firewall Manager Simulator

print("welcome to the aws firewall manager")
policy_name = input("Enter your policy name : ")
num_account = int(input("Enter the num of account to which you want to apply policy: "))

print("applying policy")
print("policy_name : ", policy_name)
print("num_account : ", num_account)

if num_account > 50:
    print("it is normally apply to all and your system is properly is secure")
else:
    print("policy applied successfully to", num_account, "accounts.")
