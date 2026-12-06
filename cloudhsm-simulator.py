# AWS CloudHSM Simulator

print("welcome to the hsm :")
print("intilazing the dedicated hardware secure module :")

hardware_pin = input("enter the hardware pin : ")

print("verfying the pin with cloudhsm.......")

if hardware_pin == "1234":
    print("access granted")
    print("you can now gurrantee and store your encryption keys")
    print("status : key is 100 percent safe")
else:
    print("access denied ....")
    print("key is not saved properly")
