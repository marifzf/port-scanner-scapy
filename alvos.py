import argparse
import ipaddress
import socket

def ler_alvos(texto):
    texto = texto.strip()

    if '/' in texto:
        try:
            rede = ipaddress.IPv4Network(texto, strict=False)
        except ValueError:
            raise argparse.ArgumentTypeError(f'{texto} não é uma rede valida')
        ips = []
        for ip in rede.hosts():
            ips.append(str(ip))
        return ips

    try:
        ipaddress.IPv4Address(texto)
        return[texto]
    except ValueError:
        pass

    try:
        return[socket.gethostbyname(texto)]
    except socket.gaierror:
        raise argparse.ArgumentTypeError(f'não foi possivel encontrar o alvo {texto}')