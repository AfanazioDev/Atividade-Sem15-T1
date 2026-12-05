def maior_temperatura(t1, t2):
    temp1, esc1 = t1
    temp2, esc2 = t2

    if esc1 != esc2:
        if esc1 == 'C':
            temp2_comp = (temp2 - 32) * 5 / 9
        else:
            temp2_comp = (temp2 * 9 / 5) + 32
    else:
        temp2_comp = temp2

    if temp1 >= temp2_comp:
        return t1
    else:
        return t2

def ler_temperatura():
    temp = float(input())
    escala = input().upper()[0]
    return (temp, escala)

def main():
    t1 = ler_temperatura()
    t2 = ler_temperatura()

    maior = maior_temperatura(t1, t2)
    print(maior)

if __name__ == '__main__':
    main()
