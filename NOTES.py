# 1. Liste qui contiendra les notes
notes = []

# 2. Lire les notes déjà enregistrées
try:
    with open("notes.txt", "r") as f:
        for ligne in f:
            notes.append(float(ligne))
except FileNotFoundError:
    print("Aucune note enregistrée pour le moment")

# 3. Saisir de nouvelles notes
n = int(input("Combien de notes voulez-vous ajouter ? "))

for i in range(n):
    note = float(input(f"Note {i+1} : "))
    while note < 0 or note > 20:
        print("La note doit être entre 0 et 20")
        note = float(input(f"Note {i+1} : "))
    notes.append(note)

# 4. Calculer et afficher les résultats
if len(notes) > 0:
    moyenne = sum(notes) / len(notes)
    print("Les notes :", notes)
    print(f"Moyenne : {moyenne:.2f}")
    print("Note maximale :", max(notes))
    print("Note minimale :", min(notes))

    if moyenne >= 10:
        print("Validé")
    else:
        print("Non validé")
else:
    print("Aucune note")

# 5. Enregistrer toutes les notes
with open("notes.txt", "w") as f:
    for note in notes:
        f.write(f"{note}\n")
