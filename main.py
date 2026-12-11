from datetime import datetime
from depenses import (
    ajouter_depense,
    supprimer_depense,
    modifier_depense,
    afficher_depense,
    rechercher_depense,
    filtrer_par_categorie,
    filtrer_par_montant,
    filtrer_par_periode,
    montant_total_depenses,
    depense_moyenne,
    depense_plus_elevee,
    total_depenses_par_categorie
)
from utilisateur import saisir_infos, modifier_infos, afficher_infos


user = {
    "prenom": "Nadine",
    "nom": "Nadou",
    "age": 20,
    "courriel": "nadine.nadou@email.com"
}

list_depenses = [
    {
        "numero": 1,
        "montant": 45.50,
        "categorie": "Transport",
        "date": "2026-12-01",
        "description": "Essence"
    },
    {
        "numero": 2,
        "montant": 25.00,
        "categorie": "Alimentation",
        "date": "2026-12-03",
        "description": "Courses"
    },
    {
        "numero": 3,
        "montant": 80.00,
        "categorie": "Transport",
        "date": "2026-12-05",
        "description": "Réparation voiture"
    },
    {
        "numero": 4,
        "montant": 15.00,
        "categorie": "Loisirs",
        "date": "2026-12-10",
        "description": "Cinéma"
    }
]


# Gestion du profil utilisateur
def gerer_profil(utilisateur):

    if not utilisateur:
        print("\nAucun profil enregistré.")
        print("Veuillez saisir vos informations.")

        saisir_infos(utilisateur)

    else:
        print("\n===== PROFIL UTILISATEUR =====")
        afficher_infos(utilisateur)

        choix = input(
            "\n1- Modifier les informations\n"
            "0- Retour au menu principal\n"
            "Votre choix : "
        )

        if choix == "1":
            modifier_infos(utilisateur)

        elif choix != "0":
            print("Choix invalide.")


# Ajouter une dépense
def ajouter():

    try:
        montant = float(input("Entrez le montant de la dépense : "))

        if montant <= 0:
            print("Le montant doit être positif.")
            return

    except ValueError:
        print("Veuillez entrer un montant valide.")
        return

    categorie = input("Entrez la catégorie : ").strip()

    if not categorie:
        print("La catégorie ne peut pas être vide.")
        return

    date_depense = input("Entrez la date (AAAA-MM-JJ) : ")

    try:
        datetime.strptime(date_depense, "%Y-%m-%d")
    except ValueError:
        print("Format de date invalide.")
        return

    description = input("Entrez une description : ").strip()

    numero = max(
        (depense["numero"] for depense in list_depenses),
        default=0
    ) + 1

    depense = {
        "numero": numero,
        "montant": montant,
        "categorie": categorie,
        "date": date_depense,
        "description": description
    }

    ajouter_depense(list_depenses, depense)

    print("Dépense ajoutée avec succès.")


# Modifier une dépense
def modifier():

    try:
        numero = int(input("Entrez le numéro de la dépense à modifier : "))
        modifier_depense(list_depenses, numero)

    except ValueError:
        print("Veuillez entrer une valeur numérique valide.")


# Supprimer une dépense
def supprimer():

    try:
        numero = int(input("Entrez le numéro de la dépense à supprimer : "))
        supprimer_depense(list_depenses, numero)

    except ValueError:
        print("Veuillez entrer un numéro valide.")


# Rechercher une dépense
def rechercher():

    try:
        numero = int(input("Entrez le numéro de la dépense à rechercher : "))
        rechercher_depense(list_depenses, numero)

    except ValueError:
        print("Veuillez entrer un numéro valide.")


# Filtrer les dépenses
def filtrer():

    while True:

        print("\n===== FILTRER LES DÉPENSES =====")
        print("1. Filtrer par catégorie")
        print("2. Filtrer par montant")
        print("3. Filtrer par période")
        print("0. Retour")

        choix = input("Votre choix : ")

        if choix == "1":

            categorie = input("Entrez la catégorie : ").strip()

            resultat = filtrer_par_categorie(
                list_depenses, categorie
            )

            afficher_depense(resultat)

        elif choix == "2":

            try:
                montant_min = float(input("Montant minimum : "))
                montant_max = float(input("Montant maximum : "))

                if montant_min < 0 or montant_max < montant_min:
                    print("Veuillez vérifier les montants.")
                    continue

                resultat = filtrer_par_montant(
                    list_depenses, montant_min, montant_max
                )

                afficher_depense(resultat)

            except ValueError:
                print("Veuillez entrer des montants valides.")

        elif choix == "3":

            date_debut = input("Date de début (AAAA-MM-JJ) : ")
            date_fin = input("Date de fin (AAAA-MM-JJ) : ")

            try:
                debut = datetime.strptime(date_debut, "%Y-%m-%d")
                fin = datetime.strptime(date_fin, "%Y-%m-%d")

                if debut > fin:
                    print("La date de début doit précéder la date de fin.")
                    continue

                resultat = filtrer_par_periode(
                    list_depenses, date_debut, date_fin
                )

                afficher_depense(resultat)

            except ValueError:
                print("Veuillez entrer des dates valides.")

        elif choix == "0":
            break

        else:
            print("Choix invalide.")


# Afficher les statistiques
def afficher_statistiques():

    if not list_depenses:
        print("Aucune dépense disponible pour les statistiques.")
        return

    print("\n===== STATISTIQUES DES DÉPENSES =====")

    total = montant_total_depenses(list_depenses)
    moyenne = depense_moyenne(list_depenses)
    maximum = depense_plus_elevee(list_depenses)
    categories = total_depenses_par_categorie(list_depenses)

    print(f"Montant total : {total:.2f} $")
    print(f"Dépense moyenne : {moyenne:.2f} $")

    print(
        f"Dépense la plus élevée : "
        f"{maximum['montant']:.2f} $"
    )

    print("\nTotal des dépenses par catégorie :")

    for categorie, montant in categories.items():
        print(f"{categorie} : {montant:.2f} $")

def main():

    continuer = True

    while continuer:

        print("\n===== Gestion des dépenses personnelles =====")
        print("1. Gérer le profil utilisateur")
        print("2. Ajouter une dépense")
        print("3. Modifier une dépense")
        print("4. Supprimer une dépense")
        print("5. Afficher toutes les dépenses")
        print("6. Rechercher une dépense")
        print("7. Filtrer les dépenses")
        print("8. Afficher les statistiques")
        print("9. Sauvegarder les données")
        print("0. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            gerer_profil(user)

        elif choix == "2":
            ajouter()

        elif choix == "3":
            modifier()

        elif choix == "4":
            supprimer()

        elif choix == "5":
            afficher_depense(list_depenses)

        elif choix == "6":
            rechercher()

        elif choix == "7":
            filtrer()

        elif choix == "8":
            afficher_statistiques()

        elif choix == "9":
            print("La sauvegarde sera implémentée ultérieurement.")

        elif choix == "0":
            print("Au revoir !")
            continuer = False

        else:
            print("Choix invalide. Veuillez réessayer.")



if __name__ == "__main__":
    main()