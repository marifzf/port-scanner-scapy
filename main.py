import os
import ipaddress

from scapy.all import conf, L3RawSocket

from syn_scan import syn_scan
from xmas_scan import xmas_scan
from udp_scan import udp_scan

L3_PADRAO = conf.L3socket

def rodar_scan(nome, funcao, alvo, portas):
    print(f'\n --- {nome} scan ---')
    for porta in portas:
        status = funcao(alvo, porta)
        print(f'Porta {porta}: {status}')

def menu():
    print('--- selecione o scanner ---')
    print('1- SYN scan')
    print('2- XMAS scan')
    print('3- UDP scan')
    print('4- Todos os 3')
    print('0- sair')
    return input('Opcao: ')

def pedir_ip():
    while True:
        alvo = input('Digite o IP do alvo: ')
        try: 
            ipaddress.ip_address(alvo)
            return alvo
        except ValueError:
            print('IP invalido. Exemplo: 192.168.0.10\n')
            continue

def pedir_porta(porta):
    while True:
        texto = input(porta).strip()
        if texto.isdigit() and 1 <= int(texto) <= 65535:
            return int(texto)
        print('Porta invalida. Digite um numero de 1 a 65535.\n')

while True:
    opcao = menu()

    if opcao == '0':
        print('Saindo...')
        break

    if opcao not in ['1', '2', '3', '4']:
        print('Opcao invalida\n')
        continue

    alvo = pedir_ip()

    if alvo.startswith('127.'):
        conf.L3socket = L3RawSocket
    else:
        conf.L3socket = L3_PADRAO

    inicio = pedir_porta('Digite a porta inicial: ')
    fim = pedir_porta('Digite a porta final: ')

    while fim < inicio:
        print('A porta final nao pode ser menor que a inicial.\n')
        fim = pedir_porta('Digite a porta final: ')

    portas = range(inicio, fim + 1)

    match opcao:
        case '1':
            rodar_scan('SYN', syn_scan, alvo, portas)
        case '2':
            rodar_scan('XMAS', xmas_scan, alvo, portas)
        case '3':
            rodar_scan('UDP', udp_scan, alvo, portas)
        case '4':
            rodar_scan('SYN', syn_scan, alvo, portas)
            rodar_scan('XMAS', xmas_scan, alvo, portas)
            rodar_scan('UDP', udp_scan, alvo, portas)

    print()