
import json


def sauvegarder_donnees(user, list_depenses):
    donnees = {
        "utilisateur": user,
        "depenses": list_depenses
    }

    try:
        with open("donnees.json", "w", encoding="utf-8") as fichier:
            json.dump(donnees, fichier, indent=4, ensure_ascii=False)

        print("Toutes les données ont été sauvegardées avec succès.")

    except OSError:
        print("Une erreur est survenue lors de la sauvegarde.")


def charger_donnees():
    try:
        with open("donnees.json", "r", encoding="utf-8") as fichier:
            donnees = json.load(fichier)

        if not isinstance(donnees, dict):
            print("La structure du fichier JSON est invalide.")
            return {}, []

        user = donnees.get("utilisateur", {})
        list_depenses = donnees.get("depenses", [])

        if not isinstance(user, dict):
            user = {}

        if not isinstance(list_depenses, list):
            list_depenses = []

        print("Les données ont été chargées avec succès.")
        return user, list_depenses

    except FileNotFoundError:
        print("Aucun fichier de sauvegarde trouvé.")
        return {}, []

    except json.JSONDecodeError:
        print("Le fichier JSON est invalide.")
        return [], []

    except OSError:
        print("Une erreur est survenue lors du chargement.")
        return {}, []
