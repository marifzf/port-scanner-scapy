from scapy.all import IP, TCP, ICMP, sr1

def xmas_scan(alvo, porta, timeout=5):
    pacote = IP(dst=alvo)/TCP(dport=porta, flags='FPU')
    resposta = sr1(pacote, timeout=timeout, verbose=0, chainCC=True)

    if resposta is None:
        return 'Open/Filtered'
    
    elif resposta.haslayer(TCP):
        flags = resposta[TCP].flags
        if 'R' in str(flags):
            return 'Closed'
        else:
            return 'Unknown' 