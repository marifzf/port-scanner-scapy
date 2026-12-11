from scapy.all import IP, TCP, ICMP, sr1

def syn_scan(alvo, porta, timeout=5):
    pacote = IP(dst=alvo)/TCP(dport=porta, flags='S')
    resposta = sr1(pacote, timeout=timeout, verbose=0, chainCC=True)

    if resposta is None:
        return 'Filtered'
    
    elif resposta.haslayer(TCP):
        flags = resposta[TCP].flags
        if flags == 'SA':
            return 'Open'
        elif flags == 'RA':
            return 'Closed'
        else:
            return 'Unknown' 

    elif resposta.haslayer(ICMP) and resposta[ICMP].type==3 and resposta[ICMP].code in [1, 2, 3, 9, 10, 13]:
        return 'Filtered'
    else:
        return 'Unknown'
