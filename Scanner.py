import socket
target=input("Enter Domain or IP: ")
print(f"\n Scanning Target: {target}\n")
for port in  range(1,9000):
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.settimeout(0.5)
    result=s.connect_ex((target,port))
    if result==0:
        print(f"The port {port} is Open")
    s.close()
print("\n Scnning Completed !")
