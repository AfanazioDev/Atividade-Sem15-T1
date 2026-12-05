def carrega_cidades():
    resultado = []
    with open('cidades.csv', 'r', encoding='utf-8') as arquivo:
        for linha in arquivo:
            uf, ibge, nome, dia, mes, pop = linha.split(';')
            resultado.append(
                (uf, int(ibge), nome, int(dia), int(mes), int(pop))
            )
    return resultado


def main():
    meses = (
        'JANEIRO', 'FEVEREIRO', 'MARÇO', 'ABRIL', 'MAIO', 'JUNHO',
        'JULHO', 'AGOSTO', 'SETEMBRO', 'OUTUBRO', 'NOVEMBRO', 'DEZEMBRO'
    )

    dia_busca = int(input())
    mes_busca = int(input())

    cidades = carrega_cidades()

    print(f'CIDADES QUE FAZEM ANIVERSÁRIO EM {dia_busca} DE {meses[mes_busca - 1]}:')

    for uf, ibge, nome, dia, mes, pop in cidades:
        if dia == dia_busca and mes == mes_busca:
            print(f'{nome}({uf})')


if __name__ == '__main__':
    main()
