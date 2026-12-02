

while True:
    numero_usuario = input('Digite um número inteiro: ')

    try:
        numero_usuario = int(numero_usuario)
        if numero_usuario % 2 == 0:
            print('Seu número é PAR')
            break
        else:
            print('Seu número é IMPAR')  
            break  
           
    except:
        print('Digite um número!')

