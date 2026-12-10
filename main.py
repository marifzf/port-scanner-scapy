import argparse
from portas import ler_portas
from alvos import ler_alvos
from syn_scan import syn_scan
from udp_scan import udp_scan
from xmas_scan import xmas_scan

def rodar_scan(nome, funcao, alvo, portas, timeout):
    print(f'\n --- {nome} scan ---')
    for porta in portas:
        status = funcao(alvo, porta, timeout)
        print(f'Porta {porta}: {status}')

parser = argparse.ArgumentParser()

parser.add_argument('alvos', type=ler_alvos, help='ip, rede ou nome do alvo')
parser.add_argument('-p', '--portas', type=ler_portas, default='1-1024', help='portas a escanear')
parser.add_argument('-sS', dest='syn', action='store_true', help='SYN scan')
parser.add_argument('-sX', dest='xmas', action='store_true', help='XMAS scan')
parser.add_argument('-sU', dest='udp', action='store_true', help='UDP scan')
parser.add_argument('-t', '--timeout', type=float, default=2, help='Segundos esperando resposta (padrao: 2)')


args = parser.parse_args()

if not args.syn and not args.xmas and not args.udp:
    args.syn = True

    for alvo in args.alvos:
        print(f'Alvo:{alvo}')
        if args.syn:
            rodar_scan('SYN', syn_scan, alvo, args.portas, args.timeout)
        if args.xmas:
            rodar_scan('XMAS', xmas_scan, alvo, args.portas, args.timeout)
        if args.udp:
            rodar_scan('UDP', udp_scan, alvo, args.portas, args.timeout)