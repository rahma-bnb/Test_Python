from fastapi import FastAPI
import ipaddress

app = FastAPI()

@app.get("/hosts")
def get_hosts():
    net = ipaddress.ip_network("192.168.10.0/26")
    return {
        "reseau": str(net),
        "hosts": [str(h) for h in net.hosts()]
    }
    
@app.get("/count")
def count_hosts(network: str):
    net = ipaddress.ip_network(network)
    return {
        "reseau": network,
        "nombre_hotes": net.num_addresses - 2
    }
    
@app.get("/analyse")
def analyse(network: str):
    net = ipaddress.ip_network(network)
    hosts = list(net.hosts())

    return {
        "reseau": str(net.network_address),
        "masque": net.prefixlen,
        "broadcast": str(net.broadcast_address),
        "passerelle": str(hosts[0]),
        "nombre_hotes": net.num_addresses - 2,
        "hosts": [str(h) for h in hosts]
    }

