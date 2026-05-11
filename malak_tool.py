import socket

def get_my_info():
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)

    print("\n--- My Device Information ---")
    print("Hostname:", hostname)
    print("Local IP:", ip)

def get_domain_ip():
    domain = input("Enter domain name, example google.com: ")

    try:
        ip = socket.gethostbyname(domain)
        print("\n--- Domain IP Result ---")
        print("Domain:", domain)
        print("IP Address:", ip)
    except:
        print("Could not find IP for this domain.")

def get_service_name():
    port = input("Enter port number, example 80: ")

    try:
        port = int(port)
        service = socket.getservbyport(port)
        print("\n--- Service Result ---")
        print("Port:", port)
        print("Service:", service)
    except:
        print("Unknown service or invalid port.")

while True:
    print("\n Malak Tool ")
    print("1. Get my device information")
    print("2. Get IP of a domain")
    print("3. Get service name from port")
    print("4. About the tool")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        get_my_info()
    elif choice == "2":
        get_domain_ip()
    elif choice == "3":
        get_service_name()
    elif choice == "4":
        print("\nThis is a simple information gathering tool.")
        print("It can show device info, domain IP, and service names.")
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
