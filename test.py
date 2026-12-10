
from depenses import *

# Données de départ pour les différents scénarios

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


# SCÉNARIO 1 : AJOUTER UNE DÉPENSE

print("\n========== TEST 1 : AJOUT ==========")

nouvelle_depense = {
    "numero": 5,
    "montant": 30.00,
    "categorie": "Santé",
    "date": "2026-12-12",
    "description": "Pharmacie"
}

ajouter_depense(list_depenses, nouvelle_depense)

assert len(list_depenses) == 5
assert nouvelle_depense in list_depenses

print("TEST RÉUSSI : la dépense a été ajoutée.")


# SCÉNARIO 2 : AFFICHER LES DÉPENSES

print("\n========== TEST 2 : AFFICHAGE ==========")

afficher_depense(list_depenses)


# SCÉNARIO 3 : RECHERCHER UNE DÉPENSE

print("\n========== TEST 3 : RECHERCHE ==========")

print("Recherche d'une dépense existante :")
rechercher_depense(list_depenses, 2)

print("Recherche d'une dépense inexistante :")
rechercher_depense(list_depenses, 10)


# SCÉNARIO 4 : MODIFIER UNE DÉPENSE

print("\n========== TEST 4 : MODIFICATION ==========")

print("Dépense avant modification :")
afficher_depense([list_depenses[0]])

print("Modifie maintenant la dépense numéro 1.")
modifier_depense(list_depenses, 1)

print("Dépense après modification :")
afficher_depense([list_depenses[0]])


# SCÉNARIO 5 : SUPPRIMER UNE DÉPENSE

print("\n========== TEST 5 : SUPPRESSION ==========")

supprimer_depense(list_depenses, 2)

assert len(list_depenses) == 4
assert all(d["numero"] != 2 for d in list_depenses)

print("TEST RÉUSSI : la dépense numéro 2 a été supprimée.")

print("Tentative de suppression d'une dépense inexistante :")
supprimer_depense(list_depenses, 99)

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
# SCÉNARIO 6 : FILTRER PAR CATÉGORIE

print("\n========== TEST 6 : FILTRAGE PAR CATÉGORIE ==========")

resultat = filtrer_par_categorie(list_depenses, "Transport")

assert len(resultat) == 2
assert all(d["categorie"] == "Transport" for d in resultat)

print("Dépenses de la catégorie Transport :")
afficher_depense(resultat)

print("TEST RÉUSSI.")


# SCÉNARIO 7 : FILTRER PAR MONTANT

print("\n========== TEST 7 : FILTRAGE PAR MONTANT ==========")

resultat = filtrer_par_montant(list_depenses, 20, 60)

assert all(20 <= d["montant"] <= 60 for d in resultat)

print("Dépenses entre 20 et 60 dollars :")
afficher_depense(resultat)

print("TEST RÉUSSI.")


# SCÉNARIO 8 : FILTRER PAR PÉRIODE

print("\n========== TEST 8 : FILTRAGE PAR PÉRIODE ==========")

resultat = filtrer_par_periode(
    list_depenses,
    "2026-12-01",
    "2026-12-05"
)

assert all(
    "2026-12-01" <= d["date"] <= "2026-12-05"
    for d in resultat
)

print("Dépenses du 1er au 5 décembre :")
afficher_depense(resultat)

print("TEST RÉUSSI.")


# SCÉNARIO 9 : MONTANT TOTAL

print("\n========== TEST 9 : MONTANT TOTAL ==========")

total = montant_total_depenses(list_depenses)

print("Montant total :", total, "$")

assert total == 165.50

print("TEST RÉUSSI.")


# SCÉNARIO 10 : DÉPENSE MOYENNE

print("\n========== TEST 10 : DÉPENSE MOYENNE ==========")

moyenne = depense_moyenne(list_depenses)

print("Dépense moyenne :", moyenne, "$")

assert abs(moyenne - 41.375) < 0.000001

print("TEST RÉUSSI.")


# SCÉNARIO 11 : DÉPENSE LA PLUS ÉLEVÉE

print("\n========== TEST 11 : DÉPENSE MAXIMALE ==========")

depense_max = depense_plus_elevee(list_depenses)

print("Dépense la plus élevée :", depense_max)

assert depense_max["numero"] == 3
assert depense_max["montant"] == 80

print("TEST RÉUSSI.")


# SCÉNARIO 12 : TOTAL PAR CATÉGORIE

print("\n========== TEST 12 : TOTAL PAR CATÉGORIE ==========")

statistiques = total_depenses_par_categorie(list_depenses)

print("Total des dépenses par catégorie :")
print(statistiques)

assert statistiques["Transport"] == 125.50
assert statistiques["Alimentation"] == 25
assert statistiques["Loisirs"] == 15

print("TEST RÉUSSI.")


# SCÉNARIO 13 : TEST AVEC UNE LISTE VIDE

print("\n========== TEST 13 : LISTE VIDE ==========")

depenses_vides = []

afficher_depense(depenses_vides)

assert montant_total_depenses(depenses_vides) == 0
assert depense_moyenne(depenses_vides) == 0
assert depense_plus_elevee(depenses_vides) is None
assert total_depenses_par_categorie(depenses_vides) == {}

print("TEST RÉUSSI : les statistiques fonctionnent avec une liste vide.")


print("\n========== FIN DES TESTS ==========")
