import tkinter as tk
from tkinter import ttk
from datetime import datetime
import csv
import os

# === CHEMINS ===
BASE_DIR = os.path.join(os.path.dirname(__file__), "data")
JOURNAL_DIR = os.path.join(BASE_DIR, "journal")
CLOTURE_DIR = os.path.join(BASE_DIR, "clotures")
os.makedirs(JOURNAL_DIR, exist_ok=True)
os.makedirs(CLOTURE_DIR, exist_ok=True)

# === DATES ===
DATE_JOUR = datetime.now().strftime("%Y-%m-%d")
MOIS_ANNEE = datetime.now().strftime("%Y-%m")
FICHIER_CSV = os.path.join(JOURNAL_DIR, f"journal_{MOIS_ANNEE}.csv")

# === INITIALISATION CSV ===
if not os.path.exists(FICHIER_CSV):
    with open(FICHIER_CSV, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file, delimiter=';')
        writer.writerow(["Date", "Heure", "Type", "Montant", "Note"])

# === CHARGER LE SOLDE DE LA VEILLE ===
def lire_solde_prec():
    fichiers = sorted(os.listdir(CLOTURE_DIR))
    fichiers = [f for f in fichiers if f.startswith("caisse_") and f.endswith(".txt")]

    for fichier in reversed(fichiers):
        chemin = os.path.join(CLOTURE_DIR, fichier)
        try:
            with open(chemin, "r", encoding="utf-8") as f:
                lignes = f.readlines()
                for ligne in reversed(lignes):
                    if "Solde caisse espèces" in ligne:
                        parts = ligne.strip().split("Solde caisse espèces :")
                        if len(parts) == 2:
                            return float(parts[1].strip())
        except:
            continue
    return 0
SOLDE_PRECEDENT = lire_solde_prec()
jour_cloture = False

# === ENREGISTRER UN MOUVEMENT ===
def enregistrer():
    date = DATE_JOUR
    heure = datetime.now().strftime("%H:%M:%S")
    type_op = type_var.get()
    montant = montant_var.get()
    note = note_var.get()

    if not montant:
        statut_var.set("Veuillez entrer un montant.")
        return
    try:
        montant = float(montant)
    except:
        statut_var.set("Montant invalide.")
        return

    with open(FICHIER_CSV, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file, delimiter=';')
        writer.writerow([date, heure, type_op, montant, note])

    liste_saisie.insert(tk.END, f"{type_op} | {montant:.0f} | {note}")
    montant_var.set("")
    note_var.set("")
    statut_var.set("Enregistré.")
    mettre_a_jour_totaux()

# === METTRE À JOUR TOTAUX ===
def mettre_a_jour_totaux():
    total_entrees = 0
    total_sorties = 0
    if os.path.exists(FICHIER_CSV):
        with open(FICHIER_CSV, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter=';')
            for row in reader:
                if row['Date'] == DATE_JOUR:
                    try:
                        montant = float(row['Montant'])
                        if row['Type'] == "Entrée":
                            total_entrees += montant
                        elif row['Type'] == "Sortie":
                            total_sorties += montant
                    except:
                        continue
    solde_jour = total_entrees - total_sorties
    solde_total = SOLDE_PRECEDENT + solde_jour
    total_label_var.set(f"Entrées : {total_entrees:.0f} | Sorties : {total_sorties:.0f} | Caisse actuelle : {solde_total:.0f}")

# === CLÔTURER LA JOURNÉE ===
def cloturer():
    global jour_cloture
    if jour_cloture:
        statut_var.set("Clôture déjà effectuée.")
        return

    entrees, sorties = 0, 0
    nb_entree, nb_sortie = 0, 0
    if os.path.exists(FICHIER_CSV):
        with open(FICHIER_CSV, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter=';')
            for row in reader:
                if row['Date'] == DATE_JOUR:
                    try:
                        montant = float(row['Montant'])
                        if row['Type'] == "Entrée":
                            entrees += montant
                            nb_entree += 1
                        elif row['Type'] == "Sortie":
                            sorties += montant
                            nb_sortie += 1
                    except:
                        continue

    solde = SOLDE_PRECEDENT + (entrees - sorties)
    chemin_cloture = os.path.join(CLOTURE_DIR, f"caisse_{MOIS_ANNEE}.txt")
    if os.path.exists(chemin_cloture):
        with open(chemin_cloture, "r", encoding="utf-8") as f:
            if DATE_JOUR in f.read():
                statut_var.set("Clôture déjà faite.")
                jour_cloture = True
                return

    with open(chemin_cloture, "a", encoding="utf-8") as f:
        f.write(f"{DATE_JOUR} | Entrées : {nb_entree} / {entrees:.0f} | Sorties : {nb_sortie} / {sorties:.0f} | Solde caisse espèces : {solde:.0f}\n")

    jour_cloture = True
    statut_var.set("Clôture enregistrée.")
    liste_saisie.delete(0, tk.END)

# === INTERFACE ===
fenetre = tk.Tk()
fenetre.title("Journal de Caisse - Espèces uniquement")
fenetre.geometry("500x500")

type_var = tk.StringVar(value="Entrée")
tk.Label(fenetre, text="Type :").pack()
type_menu = ttk.Combobox(fenetre, textvariable=type_var, values=["Entrée", "Sortie"])
type_menu.pack()

montant_var = tk.StringVar()
tk.Label(fenetre, text="Montant :").pack()
tk.Entry(fenetre, textvariable=montant_var).pack()

note_var = tk.StringVar()
tk.Label(fenetre, text="Note :").pack()
tk.Entry(fenetre, textvariable=note_var).pack()

tk.Button(fenetre, text="Enregistrer", command=enregistrer).pack(pady=10)

liste_saisie = tk.Listbox(fenetre, width=60)
liste_saisie.pack(pady=5)

tk.Button(fenetre, text="Clôturer la journée", command=cloturer).pack(pady=5)

statut_var = tk.StringVar()
tk.Label(fenetre, textvariable=statut_var, fg="green").pack()

total_label_var = tk.StringVar()
tk.Label(fenetre, textvariable=total_label_var, font=("Arial", 10, "bold"), fg="blue").pack(pady=10)

# === PIED DE PAGE INTERFACE ===
pied_de_page = tk.Label(
    fenetre,
    text="© DEV_SASHOTUA - VERSION /001 - 16 août 2025 - License GPL GNU v3",
    font=("Arial", 8),
    fg="gray"
)
pied_de_page.pack(side="bottom", pady=5)

# === CHARGER L'HISTORIQUE DU JOUR ===
def charger_liste_du_jour():
    if os.path.exists(FICHIER_CSV):
        with open(FICHIER_CSV, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file, delimiter=';')
            for row in reader:
                if row['Date'] == DATE_JOUR:
                    liste_saisie.insert(tk.END, f"{row['Type']} | {row['Montant']} | {row['Note']}")

charger_liste_du_jour()
mettre_a_jour_totaux()
fenetre.mainloop()
