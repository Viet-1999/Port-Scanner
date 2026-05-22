import socket
from common_ports import ports_and_services


def get_open_ports(target, port_range, verbose=False):
    open_ports = []
    display_hostname = None

    try:
        socket.inet_aton(target)
        ip_address = target
        try:
            display_hostname = socket.gethostbyaddr(ip_address)[0]
        except socket.herror:
            pass
    except socket.error:
        parts = target.split(".")
        if len(parts) == 4 and all(part.isdigit() for part in parts):
            return "Error: Invalid IP address"
        try:
            ip_address = socket.gethostbyname(target)
            display_hostname = target
        except socket.gaierror:
            return "Error: Invalid hostname"

    for port in range(port_range[0], port_range[1] + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        try:
            if sock.connect_ex((ip_address, port)) == 0:
                open_ports.append(port)
        finally:
            sock.close()

    if verbose:
        if display_hostname:
            result = f"Open ports for {display_hostname} ({ip_address})\nPORT     SERVICE"
        else:
            result = f"Open ports for {ip_address}\nPORT     SERVICE"
        for port in open_ports:
            result += f"\n{port:<5}    {ports_and_services[port]}"
        return result

    return open_ports
