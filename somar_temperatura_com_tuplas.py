def celsius_para_fahrenheit(c):
    return (c * 9 / 5) + 32

def fahrenheit_para_celsius(f):
    return (f - 32) * 5 / 9

def somar_temperaturas(temp1, temp2):
    valor1, escala1 = temp1
    valor2, escala2 = temp2

    escala1 = escala1.upper()
    escala2 = escala2.upper()

    if escala1 == escala2:
        soma = valor1 + valor2
    else:
        if escala2 == 'C':
            valor1_convertido = fahrenheit_para_celsius(valor1)
        else:
            valor1_convertido = celsius_para_fahrenheit(valor1)

        soma = valor1_convertido + valor2

    return (round(soma, 4), escala2)

def main():
    v1 = float(input().strip())
    e1 = input().strip().upper()
    v2 = float(input().strip())
    e2 = input().strip().upper()

    t1 = (v1, e1)
    t2 = (v2, e2)

    resultado = somar_temperaturas(t1, t2)
    print(resultado)

if __name__ == '__main__':
    main()
