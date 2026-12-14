import argparse
import os
import sys
import logging
import socket
from portas import ler_portas
from alvos import ler_alvos
from syn_scan import syn_scan
from udp_scan import udp_scan
from xmas_scan import xmas_scan
from ping_sweep import ping_sweep
from os_detect import os_detect

logging.getLogger('scapy.runtime').setLevel(logging.ERROR)

def servico(porta, protocolo):
    try:
        return socket.getservbyport(porta,protocolo)
    except OSError:
        return 'Desconhecido'

def rodar_scan(nome, funcao, alvo, portas, timeout):
    print(f'\n --- {nome} scan ---')
    if nome == 'UDP':
        protocolo = 'udp'
    else:
        protocolo = 'tcp'
    for porta in portas:
        status = funcao(alvo, porta, timeout)
        print(f'Porta {porta}/{protocolo}: {status} {servico(porta, protocolo)}')

parser = argparse.ArgumentParser()

parser.add_argument('alvos', type=ler_alvos, help='ip, rede ou nome do alvo')
parser.add_argument('-p', '--portas', type=ler_portas, default='1-1024', help='portas a escanear')
parser.add_argument('-sS', dest='syn', action='store_true', help='SYN scan')
parser.add_argument('-sX', dest='xmas', action='store_true', help='XMAS scan')
parser.add_argument('-sU', dest='udp', action='store_true', help='UDP scan')
parser.add_argument('-t', '--timeout', type=float, default=2, help='Segundos esperando resposta (padrao: 2)')
parser.add_argument('-sn', dest='so_descoberta', action='store_true', help='descobre hosts ativos')
parser.add_argument('-Pn', dest='sem_descoberta', action='store_true', help='sem ping e escaneia todos os alvos')
parser.add_argument('-O', dest='os_detect', action='store_true', help='tenta descobrir o sistema operacional')

args = parser.parse_args()

if os.geteuid() != 0:
    print('Erro: precisa de permissao de root, esecute com sudo')
    sys.exit()
    
if not args.syn and not args.xmas and not args.udp:
    args.syn = True

try:
    if args.sem_descoberta:
        ativos = args.alvos
    else:
        ativos = ping_sweep(args.alvos, args.timeout)

    if args.so_descoberta:
        sys.exit()

    if not ativos:
        print('Nenhum host ativo. Se o alvo bloqueia ping, tente -Pn')
        sys.exit()

    for alvo in ativos:
        print(f'\n========== Alvo: {alvo} ==========')
        if args.syn:
            rodar_scan('SYN', syn_scan, alvo, args.portas, args.timeout)
        if args.xmas:
            rodar_scan('XMAS', xmas_scan, alvo, args.portas, args.timeout)
        if args.udp:
            rodar_scan('UDP', udp_scan, alvo, args.portas, args.timeout)
        if args.os_detect:
            print(f'Sistema operacional: {os_detect(alvo, args.timeout)}')
except KeyboardInterrupt:
    print('\nScan interrompido pelo usuario.')
    sys.exit()    