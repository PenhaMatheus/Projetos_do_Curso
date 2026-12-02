lista_de_compras = []
desejos = ''
traco = 100*'-'
while True:
    print('Selecione uma opção!')   
    letra_input = input('[i] Inserir [a] Apagar [l] Listar: ' ).upper()
     
    if len(letra_input) > 1:
          print(traco)
          print('Digite somente a letra inicial da ação!')
          print('\033[1;31m[i] ou [a] ou [l] ' ,'\033[0;39m' )   
          print(traco)
          continue
    
    if letra_input.startswith('I'):
        print(traco)
        desejos = input('Digite o que você vai adicionar:  ') 
        print(f'Você quer inserir {desejos} na lista?')
        escolha_inserir = input('[s]sim [n]não: ' ).upper()
        if escolha_inserir.startswith('S'):
             lista_de_compras.append(desejos)
             print(f'{desejos} foi adicionado')
             print(traco)
             continue
        else:
             print(f'{desejos} não foi adicionado a lista!')
             print(traco)
             continue
       
    
    if letra_input.startswith('A'):
         print(traco)
         print('Esses são os itens da lista!')
         for itens_lista in enumerate(lista_de_compras):
              print(f'Índice: {itens_lista[0]}  Descrição: {itens_lista[1]}')
              print(traco)
              item_excluido = int(input('Informe o índice do item que deseja excluir: '))
              print('Você realmente deseja excluir?')              
              escolha_inserir = input('[s]sim [n]não: ' ).upper()
              if escolha_inserir.startswith('S'):
                   print(f'O item {item_excluido} foi excluído!')
                   del lista_de_compras[item_excluido]
                   print(traco)
                   continue
              else:   
                   print(f'O item {item_excluido}, não foi excluído')
                   print(traco)
                   continue

    if letra_input.startswith('L'):
         print('Esses são os itens da lista:')
         for itens_lista in enumerate(lista_de_compras):
              print(traco)
              print(f'Índice: {itens_lista[0]}  Descrição: {itens_lista[1]}')
              print(traco)
              continue
         else:
              if not lista_de_compras:
               print('Lista está vazia')
               print(traco)


    print('Deseja sair?')
    escolha_sair = input('[s]sim [n]não: ' ).upper()
    if escolha_sair.startswith('S'):
          print('Tenha um bom dia!')
          break
    else:
          print(traco)
          continue             
         
              
          
   
        
    
 
    