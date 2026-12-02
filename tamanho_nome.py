nome = input('Digite seu nome: ')

if len(nome) < 4 :
    print('Seu nome é curto!')
elif 4 < len(nome) < 6:
    print('Seu nome é normal!') 
else:
    print('Seu nome é grande!')    
    