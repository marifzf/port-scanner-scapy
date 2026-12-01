from scapy.all import *

conf.L3socket = L3RawSocket

def port_scan(alvo, porta):
    pacote = IP(dst=alvo)/TCP(dport=porta, flags='S')
    resposta = sr1(pacote, timeout=5, verbose=0)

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

def xmas_scan(alvo, porta):
    pacote = IP(dst=alvo)/TCP(dport=porta, flags='FPU')
    resposta = sr1(pacote, timeout=5, verbose=0)

    if resposta is None:
        return 'Open/Filtered'
    
    elif resposta.haslayer(TCP):
        flags = resposta[TCP].flags
        if 'R' in str(flags):
            return 'Closed'
        else:
            return 'Unknown' 

    elif resposta.haslayer(ICMP) and resposta[ICMP].type==3 and resposta[ICMP].code in [1, 2, 3, 9, 10, 13]:
        return 'Filtered'
    else:
        return 'Unknown'

def udp_scan(alvo, porta):
    pacote = IP(dst=alvo)/UDP(dport=porta)
    resposta = sr1(pacote, timeout=5, verbose=0)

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


alvo = input('Digite o Ip do alvo: ')
inicio = int(input('Digite a porta inicial: '))
fim = int(input('Digite a porta final: '))

portas = range(inicio, fim + 1)

for porta in portas:
    status = udp_scan(alvo, porta)
    print(f'Porta {porta}: {status}')