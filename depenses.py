def ajouter_depense(list_depenses,depense):
    list_depenses.append(depense)
    return list_depenses

def supprimer_depense(list_depenses,numero):
    for depense in list_depenses:
        if depense['numero'] == numero:
            list_depenses.remove(depense)
            print("Dépense supprimée avec succès.")
            return list_depenses

    print("Aucune dépense trouvée.")
    return list_depenses


def modifier_depense(list_depenses, numero):
    for depense in list_depenses:
        if depense['numero'] == numero:

            choix = input(
                "Quelle information voulez-vous modifier ?\n"
                "1- Montant\n"
                "2- Catégorie\n"
                "3- Date\n"
                "4- Description\n"
            )

            if choix == '1':
                depense['montant'] = float(input("Nouveau montant : "))

            elif choix == '2':
                depense['categorie'] = input("Nouvelle catégorie : ")

            elif choix == '3':
                depense['date'] = input("Nouvelle date : ")

            elif choix == '4':
                depense['description'] = input("Nouvelle description : ")

            else:
                print("Choix invalide.")
                return list_depenses

            print("Dépense modifiée avec succès.")
            return list_depenses

    print("Aucune dépense trouvée.")
    return list_depenses

def afficher_depense(list_depenses):
    if not list_depenses:
        print("Aucune dépense enregistrée.")
    else:
        for depense in list_depenses:
            print("\n------ DÉPENSE N", depense['numero'], "------")
            print(f"Montant : {depense['montant']} $")
            print(f"Catégorie : {depense['categorie']}")
            print(f"Date : {depense['date']}")
            print(f"Description : {depense['description']}")

def rechercher_depense(list_depenses,numero):
    if not list_depenses:
        print(f"la depense numero {numero} n'existe pas ")
    else:
        trouve = False
        for i  in range(len(list_depenses)):
            if list_depenses[i]['numero'] == numero:
                print(f" la depense numero {numero} est a l'indice {i} de la liste")
                trouve = True
                break
        if not trouve:
            print(f"la depense numero {numero} n'existe pas ")
def filtrer_par_categorie(list_depenses, categorie):
    depenses_trouvees = []

    for depense in list_depenses:
        if depense['categorie'].lower() == categorie.lower():
            depenses_trouvees.append(depense)

    return depenses_trouvees
def filtrer_par_montant(list_depenses, montant_min, montant_max):
    depenses_trouvees = []

    for depense in list_depenses:
        if montant_min <= depense['montant'] <= montant_max:
            depenses_trouvees.append(depense)

    return depenses_trouvees
from datetime import datetime

def filtrer_par_periode(list_depenses, date_debut, date_fin):
    depenses_trouvees = []

    date_debut = datetime.strptime(date_debut, "%Y-%m-%d").date()
    date_fin = datetime.strptime(date_fin, "%Y-%m-%d").date()

    for depense in list_depenses:
        date_depense = datetime.strptime(depense['date'], "%Y-%m-%d").date()

        if date_debut <= date_depense <= date_fin:
            depenses_trouvees.append(depense)

    return depenses_trouvees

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
        "date": "2026-12-02",
        "description": "Courses"
    }
]

print(filtrer_par_categorie(list_depenses,'alimentation'))