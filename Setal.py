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
def main():

        menu()
        choix = input("Entrez votre choix: ")
        if choix == "1":
            ajouter_menage()
        elif choix == "0":
            print("Au revoir!")
        
        else:
            print("Choix invalide!")
if __name__ == "__main__":
    main()