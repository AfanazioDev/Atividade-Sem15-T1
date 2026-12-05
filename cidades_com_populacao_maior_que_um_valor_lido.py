def carrega_cidades():
    resultado = []
    with open('cidades.csv', 'r', encoding='utf-8') as arquivo:
        for linha in arquivo:
            uf, ibge, nome, dia, mes, pop = linha.split(';')
            resultado.append(
                (uf, int(ibge), nome, int(dia), int(mes), int(pop))
            )
    arquivo.close()
    return resultado


def main():
    cidades = carrega_cidades()
    populacao_minima = int(input())

    print(f'CIDADES COM MAIS DE {populacao_minima} HABITANTES:')

    for uf, ibge, nome, dia, mes, pop in cidades:
        if pop > populacao_minima:
            print(f'IBGE: {ibge} - {nome}({uf}) - POPULAÇÃO: {pop}')


if __name__ == '__main__':
    main()
