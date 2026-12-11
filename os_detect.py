from scapy.all import IP, ICMP, sr1


def os_detect (alvo, timeout = 2):
    resposta = sr1(IP(dst=alvo)/ICMP(), timeout=timeout, verbose=0, chainCC=True)

    if resposta is None:
        return 'Desconhecido (nao respondeu)'

    ttl = (resposta[IP].ttl)

    if ttl <= 64:
        return f'Linux (TTL{ttl})'
    elif ttl <= 128:
        return f'Windows (TTL{ttl})'
    else:
        return f'Equipamento de rede (TTL{ttl})'