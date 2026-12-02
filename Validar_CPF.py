"""
Calculo do primeiro dígito do CPF
CPF: 746.824.890-70
Colete a soma dos 9 primeiros dígitos do CPF
multiplicando cada um dos valores por uma
contagem regressiva começando de 10

Ex.:  746.824.890-70 (746824890)
   10  9  8  7  6  5  4  3  2
*  7   4  6  8  2  4  8  9  0
   70  36 48 56 12 20 32 27 0

Somar todos os resultados: 
70+36+48+56+12+20+32+27+0 = 301
Multiplicar o resultado anterior por 10
301 * 10 = 3010
Obter o resto da divisão da conta anterior por 11
3010 % 11 = 7
Se o resultado anterior for maior que 9:
    resultado é 0
contrário disso:
    resultado é o valor da conta

O primeiro dígito do CPF é 7
"""
cpf = '74682489070'
cpf1 = int(cpf[0]) * 10 
cfp2 = int(cpf[1]) * 9
cfp3 = int(cpf[2]) * 8
cfp4 = int(cpf[3]) * 7
cfp5 = int(cpf[4]) * 6
cfp6 = int(cpf[5]) * 5
cfp7 = int(cpf[6]) * 4
cfp8 = int(cpf[7]) * 3
cfp9 = int(cpf[8]) * 2

soma = cpf1 + cfp2 + cfp3 + cfp4 + cfp5 + cfp6 + cfp7 +cfp8 + cfp9

soma_x_10 = int(soma) * 10

resto_soma = soma_x_10 % 11 
print(resto_soma)