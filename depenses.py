def ajouter_depense(list_depenses,depense):
    list_depenses.append(depense)
    return list_depenses

def supprimer_depense(list_depenses,depense):
    list_depenses.remove(depense)
list_depenses = []

depense = {
    "numero": 1,
    "montant": 45.50,
    "categorie": "Transport",
    "date": "2026-12-01",
    "description": "Essence"
}

print(ajouter_depense(list_depenses,depense))
print(supprimer_depense(list_depenses,depense))
print(list_depenses)