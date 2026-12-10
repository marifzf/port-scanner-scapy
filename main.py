import argparse
from portas import ler_portas
from syn_scan import syn_scan
from udp_scan import udp_scan
from xmas_scan import xmas_scan

def rodar_scan(nome, funcao, alvo, portas, timeout):
    print(f'\n --- {nome} scan ---')
    for porta in portas:
        status = funcao(alvo, porta)
        print(f'Porta {porta}: {status}')

parser = argparse.ArgumentParser()

parser.add_argument('alvo', help='ip do alvo')
parser.add_argument('-p', '--portas', type=ler_portas, default='1-65535', help='portas a escanear')
parser.add_argument('-sS', dest='syn', action='store_true', help='SYN scan')
parser.add_argument('-sX', dest='xmas', action='store_true', help='XMAS scan')
parser.add_argument('-sU', dest='udp', action='store_true', help='UDP scan')
parser.add_argument('-t', '--timeout', type=float, default=2, help='Segundos esperando resposta (padrao: 2)')


args = parser.parse_args()

if not args.syn and not args.xmas and not args.udp:
    args.syn = True

if args.syn:
    rodar_scan('SYN', syn_scan, args.alvo, args.portas, args.timeout)
if args.xmas:
    rodar_scan('XMAS', xmas_scan, args.alvo, args.portas, args.timeout)
if args.udp:
    rodar_scan('UDP', udp_scan, args.alvo, args.portas, args.timeout)