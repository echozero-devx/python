Tarifs_Dechets = {
    "Déchets ménagers": {"description": "Ordures classiques", "supplement": 0},
    "Recyclables": {"description": "Plastique, verre", "supplement": 2000},
    "Électroniques": {"description": "Appareils électriques", "supplement": 5000},
    "Déchets verts": {"description": "Jardinage", "supplement": 3000},
}
Quartiers_info = {
    "Mermoz": {"nbr_menages": 1200, "frequence": "2 fois/semaine"},
    "Fann": {"nbr_menages": 800, "frequence": "2 fois/semaine"},
    "Ouakam": {"nbr_menages": 600, "frequence": "1 fois/semaine"},
    "Yoff": {"nbr_menages": 2000, "frequence": "3 fois/semaine"},   
}
menages = []
def menu():
    print("*" * 50)
    print("        BIENVENUE DANS SUNU SETAL")
    print("        Gestion de Collecte des Déchets")
    print("*" * 50)
    print("-" * 35)
    print("1. Ajouter un ménage")
    print("2. Lister les ménages")
    print("3. Planifier une collecte")
    print("4. Marquer une collecte comme effectuée")
    print("5. Afficher les zones non couvertes")
    print("6. Calculer le montant des abonnements")
    print("0. Quitter")
    print("-" * 35)

def ajouter_menage():
    print("--- Ajouter un ménage ---")
    nom = input("Entrez le nom du ménage: ")
    print("\nQuartiers disponibles: Mermoz, Fann, Ouakam, Yoff")
    quartier = input("Entrez le quartier: ")
    if quartier not in Quartiers_info:
        print("Ce quartier n'existe pas!")
        return  
    print("\nTypes de déchets disponibles: Déchets ménagers, Recyclables, Électroniques, Déchets verts")
    type_dechet = input("Entrez le type de déchet: ")
    if type_dechet not in Tarifs_Dechets:
        print("Ce type de déchet n'existe pas!")
        return
    nouveau_menage = {
        "nom": nom,
        "quartier": quartier,
        "type_dechet": type_dechet,
    }
    menages.append(nouveau_menage)
    print("-" * 35) 
    print(f" Votre ménage '{nom}' a été ajouté")
    print(f" Quartier: {quartier}")
    print(f" Type de déchet: {type_dechet}")
    print("-" * 35)
        
def main():
     while True:
        menu()
        choix = input("Entrez votre choix: ")
        if choix == "1":
            ajouter_menage()
        elif choix == "2":
            lister_menages()
            break
        elif choix == "0":
            print("Au revoir!")
            break
        
        else:
            print("Choix invalide!")
            break
        
def lister_menages():
    print("--- LISTE DES MÉNAGES ---")
    if len(menages) == 0:
        print("Y a aucun ménage enregistré.")
        return
    for i in range(len(menages)):
        menage = menages[i]
        print(f"{i+1}. Nom: {menage['nom']}")
        print(f"   Quartier: {menage['quartier']}")
        print(f"   Type: {menage['type_dechet']}")
    print(f" Nombre  Total de ménage: {len(menages)} ménages")
    
if __name__ == "__main__":
    main()