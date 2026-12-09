from utilisateur import saisir_infos,modifier_infos,afficher_infos

def main():
    utilisateur = saisir_infos({})
    afficher_infos(utilisateur)
    modifier_infos(utilisateur)




if __name__ == "__main__":
    main()