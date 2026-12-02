from scapy.all import conf, L3RawSocket

from syn_scan import syn_scan
from xmas_scan import xmas_scan
from udp_scan import udp_scan

conf.L3socket = L3RawSocket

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

while True:
    opcao = menu()

    if opcao == '0':
        print('Saindo...')
        break

    if opcao not in ['1', '2', '3', '4']:
        print('Opcao invalida\n')
        continue
 
    alvo = input('Digite o Ip do alvo: ')
    inicio = int(input('Digite a porta inicial: '))
    fim = int(input('Digite a porta final: '))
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