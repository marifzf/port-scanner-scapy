from scapy.all import IP, ICMP, sr, RandShort

def ping_sweep (alvos, timeout=2):
    pacotes = IP(dst=alvos)/ICMP(id=RandShort())
    respondidos, sem_resposta = sr(pacotes, timeout=timeout, verbose=0, chainCC=True)

    ativos = []
    for enviado, recebido in respondidos:
        if recebido[ICMP].type == 0:
            print(f'{recebido.src} respondeu ao ping')
            ativos.append(recebido.src)

    print(f'{len(ativos)} de {len(alvos)} hosts ativos')
    return ativos
