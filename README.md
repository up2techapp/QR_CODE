# Générateur de QR Codes SVG

Ce projet permet de générer automatiquement des QR codes au format SVG à partir d'une liste de codes.

## Installation

1. Installez Python 3.6 ou supérieur
2. Installez les dépendances :

```bash
pip install -r requirements.txt
```

## Utilisation

### 1. Préparer votre liste de codes

Modifiez le fichier `liste_codes.txt` et ajoutez vos codes, un par ligne :

```
ABC123
DEF456
GHI789
```

Les lignes vides et les lignes commençant par `#` sont ignorées.

### 2. Générer les QR codes

Exécutez le script :

```bash
python generer_qrcodes.py
```

### 3. Récupérer les fichiers

Les QR codes générés sont sauvegardés dans le dossier `GENERE/` au format SVG.

Chaque fichier est nommé : `qrcode_XXX_[code].svg` où :
- `XXX` est le numéro séquentiel
- `[code]` est le début du code encodé

## Format SVG

Les QR codes sont générés au format SVG, ce qui permet :
- ✅ Une qualité parfaite à toutes les tailles
- ✅ Des fichiers légers
- ✅ Une édition facile dans des logiciels comme Inkscape, Adobe Illustrator, etc.
- ✅ Une intégration simple dans des sites web

## Structure du projet

```
QR_CODE/
├── generer_qrcodes.py   # Script de génération
├── liste_codes.txt      # Liste des codes à encoder
├── requirements.txt     # Dépendances Python
├── README.md           # Ce fichier
└── GENERE/             # Dossier contenant les QR codes générés
    ├── qrcode_001_ABC123.svg
    ├── qrcode_002_DEF456.svg
    └── ...
```

## Personnalisation

Vous pouvez modifier les paramètres du QR code dans `generer_qrcodes.py` :

- `error_correction` : Niveau de correction d'erreur (L, M, Q, H)
- `box_size` : Taille de chaque case du QR code
- `border` : Taille de la bordure (en cases)

## Support

Pour toute question ou problème, créez une issue sur le dépôt GitHub.
