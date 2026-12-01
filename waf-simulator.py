# AWS WAF (Web Application Firewall) Simulator

print("welcome to the aws waf")
ip_address = input("enter the ip address : ")
request_type = input("Enter the request type : ")

print("analyzing the request from the ip address : ", ip_address)

if request_type == "sql_injection" or request_type == "xss":
    print("alert the malicious")
    print("block the request")
else:
    print("everything is normal")
    print("no suspicious activity")
