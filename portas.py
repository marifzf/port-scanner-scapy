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