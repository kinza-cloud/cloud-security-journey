# AWS IAM Identity Center (SSO) Simulator

print("welcome to the aws iam identity")
email = input("enter the email : ")
password = input("enter the password : ")

print("authenticating")

if email == "kinzacompany.com" and password == "admin124":
    print("login successfully")
    print("select account")
    print("1.dev-account")
    print("2.pro.account")
    
    choice = input("enter the your choice : ")
    
    if choice == "1":
        print("access to dev.account")
    elif choice == "2":
        print("access to pro.account")
    else:
        print("invalid account")
else:
    print("login failed , incorrect email or password")
