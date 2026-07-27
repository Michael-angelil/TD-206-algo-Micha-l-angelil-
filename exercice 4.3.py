fievre = input("Avez-vous de la fièvre ? (oui/non) : ").lower()

if fievre == "oui":
    douleurs = input("Avez-vous des douleurs ? (oui/non) : ").lower()
    if douleurs == "oui":
        print("Consulter un médecin.")
    else:
        print("Consulter un médecin.")  # Le PDF indique "Consulter un médecin" dans les deux cas
else:
    tousse = input("Toussez-vous ? (oui/non) : ").lower()
    if tousse == "oui":
        print("Repos conseillé.")
    else:
        print("Bonne santé.")