import argparse

def converter(texto):
    texto = texto.strip()

    if not texto.isdigit():
        raise argparse.ArgumentTypeError(f'a porta {texto} nao é valida')

    porta = int(texto)

    if porta < 1 or porta > 65535:
        raise argparse.ArgumentTypeError(f"a porta {porta} esta fora da faixa 1-65535")
    
    return porta

def ler_portas (texto):
    portas = []

    for parte in texto.split(','):
        if '-' in parte:
            inicio, fim = parte.split('-', 1)
            inicio = converter(inicio)
            fim = converter(fim)

            if fim < inicio:
                raise argparse.ArgumentTypeError(f"Portas invertidas: {parte}")

            portas.extend(range(inicio, fim + 1))
        else:
            portas.append(converter(parte))

    return sorted(set(portas))


#testes = ['22, 80, 100-105', '8000', '80,80,22', '22, 80', 'abc', '700000', '100-50', '0', '22, , 80']

#for t in testes:
#    try:
#        print(repr(t) , '-', ler_portas(t))
#    except argparse.ArgumentTypeError as erro:
#        print(repr(t) , '- ERRO: ', erro)