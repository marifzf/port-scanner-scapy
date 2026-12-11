from scapy.all import Ether, ARP, IP, ICMP, srp, sr

def descobrir_arp (alvos, timeout=2):
    pacote = Ether(dst='ff:ff:ff:ff:ff:ff')/ ARP(pdst=alvos)
    respondidos, sem_resposta = srp(pacote, timeout=timeout, verbose=0)

    ativos=[]
    for enviado, recebido in respondidos:
        print(f'{recebido.psrc} esta ativo (MAC {recebido.hwsrc})')
        ativos.append(recebido.psrc)
    return ativos

def descobrir_ping (alvos, timeout=2):
    pacote = IP(dst=alvos)/ICMP()
    respondidos, sem_resposta = sr(pacote, timeout=timeout, verbose=0)

    ativos=[]
    for enviado, recebido in respondidos:
        if recebido.haslayer(ICMP) and recebido[ICMP].type == 0:
            print(f'{recebido.src} esta ativo')
            ativos.append(recebido.src)
    return ativos

def descobrir(alvos, timeout=2):
    print('descoberta de hosts')
    ativos = descobrir_arp(alvos, timeout)

    restantes = []
    for ip in alvos:
        if ip not in ativos:
            restantes.append(ip)

    if restantes:
        ativos.extend(descobrir_ping(restantes, timeout))

    print(f'{len(ativos)} de {len(alvos)} hosts ativos')
    return ativos