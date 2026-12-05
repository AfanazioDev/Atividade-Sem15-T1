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

    mes_busca = int(input())
    pop_minima = int(input())

    meses = (
        '', 'janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho',
        'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'
    )

    nome_mes = meses[mes_busca]

    print(f'CIDADES COM MAIS DE {pop_minima} HABITANTES E ANIVERSÁRIO EM {nome_mes.upper()}:')

    for uf, ibge, nome, dia, mes, pop in cidades:
        if mes == mes_busca and pop > pop_minima:
            print(f'{nome}({uf}) tem {pop} habitantes e faz aniversário em {dia} de {nome_mes}.')


if __name__ == '__main__':
    main()
