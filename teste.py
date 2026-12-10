import argparse
parser = argparse.ArgumentParser()

parser.add_argument('alvo', help='ip do alvo')
parser.add_argument('-p', '--porta', default='1-1024', help='portas a escanear')
parser.add_argument('-sS', dest='syn', action='store_true', help='faz syn scan')

args = parser.parse_args()

print(args)
print('alvo: ', args.alvo)
print('portas: ', args.porta)
print('Syn scan? ', args.syn)