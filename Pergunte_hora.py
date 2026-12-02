horario = int(input('Que horas são? '))

try:
    horario = int(horario)
    if 12<= horario <= 18 :
        print('Boa tarde!')
    elif 19 <= horario <= 23:
        print('Boa noite!')
    else:
        print('Bom dia!')
except:
    print('Digite um número')            