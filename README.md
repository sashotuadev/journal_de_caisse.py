# 💵 Journal de Caisse – Espèces uniquement

### 🧭 Description

Application locale en Python (Tkinter) pour gérer une caisse manuelle au quotidien.
Pensée pour être utilisée **sans base de données**, **sans trace extérieure**, et **sans réseau**.

### 💠 Fonctionnalités

* Saisie rapide des **entrées/sorties** d’espèces
* Clôture automatique avec **calcul du solde final**
* Interface graphique minimaliste, portable
* **Aucune donnée sensible stockée ailleurs que localement**

---

### 📁 Arborescence des fichiers

Lors de la première exécution, l'application crée automatiquement cette structure locale :

```
/ton_dossier/
├── journal_caisse.py
├── README.md
└── data/
    ├── journal/
    │   └── journal_YYYY-MM.csv
    └── clotures/
        └── caisse_YYYY-MM.txt
```

Tous les fichiers sont stockés **dans le dossier `data/` à côté du script**.
Aucune dépendance à un chemin personnel.

---

### ⚙️ Utilisation

1. Lancer `journal_caisse.py`
2. Sélectionner le type (Entrée / Sortie)
3. Entrer un montant et une note
4. Enregistrer
5. À la fin de journée, cliquer sur **Clôturer la journée**

Un journal `.csv` et un récapitulatif `.txt` sont automatiquement générés.

---

### 🔐 Licence

journal_de_caisse - Licence Libre avec Clause Commerciale
Copyright © 2025 DEV_SASHOTUA

Copyright © 2025 DEV_SASHOTUA- Tous droits réservés.

Ce programme est sous Licence GNU GPL v3, avec clause additionnel restreignant l’usage commercial sans autorisation.

Vous êtes autorisé à utiliser, modifier, distribuer le code à des fin personnelles ou éducatives.

Toute utilisation commercial (revente, distribution, intégration professionnel) est interdite sans autorisation écrite de l'auteur

texte complet : http://www.gnu.org/licences/gpl-3.0.html

---

### 👤 Auteurs

* **DEV\_SASHOTUA**
contact de l'auteur : sashotua_dev@proton.me

---

###  Version

* `/001` – 16 août 2025
