from scapy.all import IP, UDP, ICMP, sr1

def udp_scan(alvo, porta, timeout=5):
    pacote = IP(dst=alvo)/UDP(dport=porta)
    resposta = sr1(pacote, timeout=timeout, verbose=0, chainCC=True)

    if resposta is None:
        return 'Open/Filtered'
    elif resposta.haslayer(ICMP) and resposta[ICMP].type==3 and resposta[ICMP].code==3:
        return 'Closed'
    elif resposta.haslayer(ICMP) and resposta[ICMP].type==3 and resposta[ICMP].code in [1, 2, 9, 10, 13]:
        return 'Filtered'
    elif resposta.haslayer(UDP):
        return 'Open'
    else:
        return 'Unknown'