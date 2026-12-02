
while True:
    try:
        n1 = int(input('Digite o primeiro número: '))
        operador = str(input('Digite um operador = (-) (+) (/) (*) : '))   
        n2 = int(input('Digite o segundo número: '))
        operador_valido = None
       
    except:
        print('Digite um número ')
        continue
    
    if  operador == '+':
            resultado = n1 + n2  
            print(f'O resultado da soma é:'  f' \033[1;31m{resultado}!' f'\033[0;39m')
            operador_valido = True 
    
    if   operador == '-':
            resultado = n1 - n2  
            print(' O resultado da subtração é:'  f' \033[1;31m{resultado}!' f'\033[0;39m')
            operador_valido = True  
    
    if   operador == '/':
            resultado = n1 // n2  
            print(f' O resultado da divisão é:' f' \033[1;31m{resultado}!' f'\033[0;39m') 
            operador_valido = True 
    
    if   operador == '*':
           resultado = n1 * n2  
           print(f' O resultado da multiplicação é:' f' \033[1;31m{resultado}!' f'\033[0;39m')   
           operador_valido = True                  

    if operador_valido == None:
          print('Digite um operador válido!')
          continue
    
    sair = input('Caso queira sair digite [S] ').upper().startswith('S')
    
    if sair == True:
        print('Se precisar, estamos aqui!!')
        break
    continue