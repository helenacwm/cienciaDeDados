# Algoritimo da Amizade 
# Autor: Helena Meegol

# Ligação feita
atender = input("A pessoa atendeu a ligação? 1 (sim) ou 2 (não): ")
while atender != "1": # Ligação é feita até a pessoa atender
    while atender not in ["1", "2"]:
        print("Opção inválida. Por favor, digite 1 para sim ou 2 para não.")
        atender = input("A pessoa atendeu a ligação? 1 (sim) ou 2 (não): ")
    if atender == "2":
        print("Tente ligar novamente.")
        atender = input("A pessoa atendeu a ligação? 1 (sim) ou 2 (não): ")

# Pessoa atendeu
print("Ótimo! Convide a pessoa para comer.")
aceitar_convite = input("A pessoa aceitou o convite? 1 (sim) ou 2 (não): ")
while aceitar_convite not in ["1", "2"]:
    print("Opção inválida. Digite 1 para sim ou 2 para não.")
    aceitar_convite = input("A pessoa aceitou o convite? 1 (sim) ou 2 (não): ")

# Aceitou o convite para comer
if aceitar_convite == "1":
    print("Parabéns! Você fez uma nova amizade.") # Começou uma amizade

# Recusou o convite para comer
elif aceitar_convite == "2":
    print("Ofereça uma bebida!")  
    aceitar_bebida = input("A pessoa aceitou a bebida? 1 (sim) ou 2 (não): ")
    while aceitar_bebida not in ["1", "2"]:
        print("Opção inválida. Digite 1 para sim ou 2 para não.")
        aceitar_bebida = input("A pessoa aceitou a bebida? 1 (sim) ou 2 (não): ")
    
    # Pessoa aceitou sair para uma bebida
    bebidas = ["chá", "café", "chocolate-quente"] # Lista de bebidas
    if aceitar_bebida == "1":
        print("Pergunte à pessoa o que ela gosta de beber:")
        print("1 - chá\n2 - café\n3 - chocolate-quente")
        escolher_bebida = input("O que ela escolheu? ")
        while escolher_bebida not in ["1", "2", "3"]:
            print("Opção inválida. Por favor, digite 1, 2 ou 3.")
            escolher_bebida = input("O que ela escolheu? ")
        bebida_escolhida = bebidas[int(escolher_bebida) - 1]
        print("Perfeito, chame sua nova amizade para um", bebida_escolhida + "!") # Começou uma amizade

    # Pessoa não aceitou sair para uma bebida
    else:
        interesses = ["jogar videogames", "assistir filmes", "sair pra correr"] # Lista de interesses
        encontrou_interesse = False # Se verdadeiro é iniciada uma amziade, caso contrário, não
        for i in interesses:
            print("Pergunte se ela gosta de", i)
            compartilhar_interesse = input("A pessoa ficou interessada? 1 (sim) ou 2 (não): ")
            while compartilhar_interesse not in ["1", "2"]:
                print("Opção inválida. Digite 1 para sim ou 2 para não.")
                compartilhar_interesse = input("A pessoa ficou interessada? 1 (sim) ou 2 (não): ")
            if compartilhar_interesse == "1":
                print("Perfeito, marque de", i, "um dia desses com sua nova amizade.") # Começou uma amizade
                encontrou_interesse = True
                break
        if encontrou_interesse == False: # Não fez amizade
            print("Que pena, vocês não tem nada em comum. Enceerre a ligação.")
