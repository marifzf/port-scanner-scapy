from scapy.all import IP, ICMP, sr1


def os_detect (alvo, timeout = 2):
    resposta = sr1(IP(dst=alvo)/ICMP(), timeout=2, verbose=0)

    if resposta is None:
        return 'Desconhecido (nao respondeu)'

    ttl = (resposta[IP].ttl)

    if ttl <= 64:
        return f'Linux (TTL{ttl})'
    elif ttl <= 128:
        return f'Windows (TTL{ttl})'
    else:
        return f'Equipamento de rede (TTL{ttl})'

if __name__ == '__main__':
    print(detectar_so('127.0.0.1'))
    print(detectar_so('192.168.141.1'))
    print(detectar_so('192.168.141.5'))