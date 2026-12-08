utilisateur = {
    'nom': 'Max',
    'prenom': 'Karl',
    'age': 20,
    'courriel': 'karl@email.com'
}
def saisir_infos(user):
    user['nom'] = input("Entrez votre nom : ").strip().lower()
    user['prenom'] = input("Entrez votre prénom : ").strip().lower()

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

    user['courriel'] = input("Entrez votre adresse courriel : ").strip().lower()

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
            new_nom = input("entrez votre nouveau  nom d'utilisateur: ")
            if not new_nom.isalpha() or not new_nom.isalnum():
                print('le nom doit etre soit numerique soit alphanumerique ')
            else:
                user['nom'] = new_nom
                print('nom modifie avec succes')
        elif choix == 2:
            new_prenom = input("entrez votre nouveau prenom d'utilisateur: ")
            if not new_prenom.isalpha() or not new_prenom.isalnum():
                print('le prenom doit etr enumerique ou alphanumerique')
            else:
                user['prenom'] = new_prenom
                print('prenom modifie avec succes')
        elif choix == 3:
            new_age = input("entrez votre age d'utilisateur: ")
            if not new_age.isdigit() or not new_age.isnumeric():
                print('l age doit etre soit numerique')
            else:
                user['age'] = int(new_age)
                print('age modifie avec succes')
        elif choix == 4:
            new_email =input("entrez votre nouveau email d'utilisateur: ")
            if not new_email.isalpha() or not new_email.isalnum() and '@' not in new_email:
                print('cette adresse est invalide')
            else:
                user['email'] = new_email
                print('adresse modifie avec succes')
        else:
            print(f"Aurevoir {user['nom']} ")
            ops = False
    return user
