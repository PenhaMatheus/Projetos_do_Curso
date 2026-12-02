palavra_secreta = 'Pernambuco'
acertos = ''
palavra_formada = ''
while True:
    letra_digitada = input('Digite uma letra: ')
    
    if  len(letra_digitada) > 1 :
        print('Digite apenas uma letra!')
        continue

    if letra_digitada in palavra_secreta:
        acertos += letra_digitada
    
    palavra_formada = ''
    for letras_secretas in palavra_secreta:
        if  letras_secretas in acertos:
            palavra_formada += letras_secretas            
        else:
            palavra_formada += '*'
    print(palavra_formada)   
    if palavra_formada == palavra_secreta:
        print('Ganho!') 
        break
    continue            
