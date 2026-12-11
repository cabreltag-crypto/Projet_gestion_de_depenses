import json

def saisir_infos(user):
    while True:
        nom = input("Entrez votre nom : ").strip().lower()
        if not  nom.replace(" ","").isalnum() or nom.isnumeric():
            print("Le nom doit etre alphanumerique.")
        else:
            user['nom'] = nom
            break

    while True:
        prenom = input("Entrez votre prenom : ").strip().lower()
        if not prenom.replace(" ", "").isalnum() or prenom.isnumeric():
            print("Le prenom doit etre alphanumerique.")
        else:
            user['prenom'] = prenom
            break
    while True:
        try:
            age = int(input("Entrez votre âge : "))
            if age <= 0:
                print("L'âge doit être positif.")
            else:
                user['age'] = age
                break
        except ValueError:
            print("Veuillez entrer un âge valide.")

    while True:
        courriel = input("Entrez votre courriel : ").strip().lower()
        if  "@" not in courriel or "." not in courriel :
            print("Le courriel doit contenir un '@' et un '.' ")
        else:
            user['courriel'] = courriel
            break
    return user


def afficher_infos(user):
    print(f'votre nom d utilisateur est: { user["nom"] } ')
    print(f"votre prenom d utilisateur est: { user['prenom'] } ")
    print(f"votre age d utilisateur est: { user['age'] } ")
    print(f'votre adresse courriel est: { user["courriel"] } ')
def modifier_infos(user):
    ops = True
    while ops:
        try:
            choix = int(input("Quelle information de l'utilisateur voulez vous modifier? \n"
                          "1- modifier votre nom \n"
                          "2- modifier votre prenom \n"
                          "3- modifier votre age \n"
                          "4- modifier votre courriel \n"
                          "0- quitter \n"))

            if choix not in [1, 2, 3, 4,0]:
                print('entrez un choix valide')
                continue

        except ValueError:
            print('veuillez saisir un nombre entier')
            continue

        if choix == 1:
            while True:
                new_nom = input("Entrez votre nouveau nom : ").strip().lower()
                if not new_nom.replace(" ", "").isalnum() or new_nom.isnumeric():
                    print("Le nom doit etre alphanumerique.")
                else:
                    user['nom'] = new_nom
                    print('nom  d utilisateur modifie avec succes')
                    break

        elif choix == 2:
            while True:
                new_prenom = input("Entrez votre nouveau prenom : ").strip().lower()
                if not new_prenom.replace(" ", "").isalnum() or new_prenom.isnumeric():
                    print("Le prenom doit etre alphanumerique.")
                else:
                    user['prenom'] = new_prenom
                    print('prenom modifie avec succes')
                    break

        elif choix == 3:
            while True:
                try:
                    new_age = int(input("Entrez votre âge : "))
                    if new_age <= 0:
                        print("L'âge doit être positif.")
                    else:
                        user['age'] = new_age
                        print('age modifie avec succes')
                        break
                except ValueError:
                    print("Veuillez entrer un âge valide.")


        elif choix == 4:
            while True:
                courriel = input("Entrez votre courriel : ").strip().lower()
                if "@" not in courriel or "." not in courriel or courriel.startswith("@") or courriel.endswith("."):
                    print("Le courriel doit contenir un '@' et un '.' ")
                else:
                    user['courriel'] = courriel
                    print('adresse modifie avec succes')
                    break

        else:
            print(f"Aurevoir {user['nom']} ")
            ops = False
    return user

 # sauvegarder utilisateur
def sauvegarder_utilisateur(user):
    with open("utilisateur.json", "w", encoding="utf-8") as fichier:
        json.dump(user, fichier, indent=4, ensure_ascii=False)

    print("Informations utilisateur sauvegardées avec succès.")

# charger infos de l utilisateur
def charger_utilisateur():
    try:
        with open("utilisateur.json", "r", encoding="utf-8") as fichier:
            user = json.load(fichier)

        print("Informations utilisateur chargées avec succès.")
        return user

    except FileNotFoundError:
        print("Aucun fichier utilisateur trouvé.")
        return {}

    except json.JSONDecodeError:
        print("Le fichier JSON est vide ou contient des données invalides.")
        return {}