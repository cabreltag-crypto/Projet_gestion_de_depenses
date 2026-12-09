utilisateur = {
    'nom': 'Max',
    'prenom': 'Karl',
    'age': 20,
    'courriel': 'karl@email.com'
}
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
                    break
                print('nom  d utilisateur modifie avec succes')
        elif choix == 2:
            while True:
                new_prenom = input("Entrez votre nouveau prenom : ").strip().lower()
                if not new_prenom.replace(" ", "").isalnum() or new_prenom.isnumeric():
                    print("Le prenom doit etre alphanumerique.")
                else:
                    user['prenom'] = new_prenom
                    break
                print('prenom modifie avec succes')
        elif choix == 3:
            while True:
                try:
                    new_age = int(input("Entrez votre âge : "))
                    if new_age <= 0:
                        print("L'âge doit être positif.")
                    else:
                        user['age'] = new_age
                        break
                except ValueError:
                    print("Veuillez entrer un âge valide.")

                print('age modifie avec succes')
        elif choix == 4:
            while True:
                courriel = input("Entrez votre courriel : ").strip().lower()
                if "@" not in courriel or "." not in courriel:
                    print("Le courriel doit contenir un '@' et un '.' ")
                else:
                    user['courriel'] = courriel
                    break
                print('adresse modifie avec succes')
        else:
            print(f"Aurevoir {user['nom']} ")
            ops = False
    return user
