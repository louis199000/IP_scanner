import ipaddress
import subprocess
from concurrent.futures import ThreadPoolExecutor
import socket

port = [22, 23, 80, 443, 445]

def is_alive(ip):  ## subprocess.run() = cmd in Windows ##  
    result = subprocess.run(['ping','-n','1', ip], capture_output = True , text = True, encoding='oem' ,errors='replace')
    if ('TTL' in result.stdout): ## Check TTL inside output
        return True
    else:
        return False 

def network_ip_is_alive(ip_network):  ## Convert Network into IP ( Multi-scanning )
    network = ipaddress.ip_network(ip_network)
    if not network.is_private:
        print("Only private network are allowed")
        return []
    alive = [] ## alive -> save ip that successfully respond to ping
    hosts = [str(h) for h in network] ## IP array
    with ThreadPoolExecutor(max_workers = 10) as pool:
        result = list(pool.map(is_alive,hosts)) 

    for ip  , ok in zip(hosts, result): 
        if ok == True :
            alive.append(ip)

    print (alive)
    return alive

def port_tool(alive):
    for ip in alive: 
        for p in port:
            with socket.socket() as s :
                s.settimeout(0.5)     
                code = s.connect_ex((ip,p))  ## Code 0 = open port
                if code == 0 :
                    print(f"{ip} has port {p} open")
            

def main():
    ip_network = input("Enter The Network : ")
    result = network_ip_is_alive(ip_network)
    port_tool(result)


main()
