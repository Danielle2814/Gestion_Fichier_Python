def menu():
    print("\n Voici le menu : ")
    print("1.Creer un fichier")
    print("2.Ecrire dans votre fichier")
    print("3.Lire votre fichier")
    print("4.Ajouter du texte dans votre fichier")
    print("5.Supprimer le contenu de votre fichier")
    print("6.Quitter le programme")


def creer_fichier(nom_fichier):
    with open(nom_fichier, "w") as fichier:
        print(f"Le fichier {nom_fichier} a ete cree avec succes.")

def ecrire_fichier(nom_fichier):
    note = input("Entrer le texte du fichier : ")
    with open(nom_fichier, "w") as fichier:
        fichier.write(note)
        print("Le texte a ete ecrit avec succes")
def lire_fichier(nom_fichier):
    try:
        with open(nom_fichier, "r") as fichier:
            contenu = fichier.read()
            print("\nContenu du fichier :")
            print(contenu)
    except FileNotFoundError:
        print("Le fichier n'existe pas. Veuillez le creer d'abord.")

def   ajouter_fichier(nom_fichier):
    ajout = input("Entrer le texte a ajouter: ")
    with open(nom_fichier, "a") as fichier:
        fichier.write(f"\n{ajout}\n")
        print("Le texte a ete ajouter avec succes.")

def supprimer_contenu(nom_fichier):
    confirm = input("Etes -vous sur de vouloir supprimer le contenu du fichier? (oui/non): ")
    if confirm.lower() != "oui":
        print("Suppression annulee.")
    else:
        with open(nom_fichier, "w") as fichier:
            fichier.write("")
            print("Le contenu de votre fichier a ete supprime avec succes.")

def main():
    nom_fichier = input("\nEntrer le nom de votre fichier avec  son extension (ex: fichier.txt): ")
    while True:
        menu()
        choix = input("Entrer votre choix (1-6): ")
        if choix == "1":
            creer_fichier(nom_fichier)
        elif choix == "2":
            ecrire_fichier(nom_fichier)
        elif choix == "3":
            lire_fichier(nom_fichier)
        elif choix == "4":
            ajouter_fichier(nom_fichier)
        elif choix == "5":
            supprimer_contenu(nom_fichier)
        elif choix == "6":
            print("Au revoir!")
            break
        else:
            print("Choix invalide. Veuillez reessayer.")  

main()                  