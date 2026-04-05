import ipaddress

reseau = ipaddress.ip_network("192.168.10.0/26")

print("Hôtes disponibles :")
for host in reseau.hosts():
    print(host)