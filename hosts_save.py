import ipaddress

reseau = ipaddress.ip_network("192.168.10.0/26")

with open("hosts.txt", "w") as f:
    for host in reseau.hosts():
        f.write(str(host) + "\n")

print("Résultat sauvegardé dans hosts.txt")