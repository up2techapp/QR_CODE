#!/usr/bin/env python3
"""
Script de génération de QR codes au format SVG
"""
import os
import sys
import qrcode
import qrcode.image.svg

def generer_qrcode_svg(data, output_path):
    """
    Génère un QR code au format SVG

    Args:
        data: Le texte/données à encoder dans le QR code
        output_path: Le chemin du fichier SVG de sortie
    """
    factory = qrcode.image.svg.SvgPathImage
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
        image_factory=factory
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(output_path)

def lire_liste_codes(fichier_liste):
    """
    Lit la liste des codes depuis un fichier

    Args:
        fichier_liste: Chemin du fichier contenant la liste des codes

    Returns:
        Liste des codes
    """
    with open(fichier_liste, 'r', encoding='utf-8') as f:
        codes = [line.strip() for line in f if line.strip() and not line.strip().startswith('#')]
    return codes

def main():
    # Vérifier que le dossier GENERE existe
    dossier_output = "GENERE"
    if not os.path.exists(dossier_output):
        os.makedirs(dossier_output)
        print(f"✓ Dossier '{dossier_output}' créé")

    # Lire la liste des codes
    fichier_liste = "liste_codes.txt"
    if not os.path.exists(fichier_liste):
        print(f"❌ Erreur: Le fichier '{fichier_liste}' n'existe pas")
        print(f"   Créez un fichier '{fichier_liste}' avec un code par ligne")
        sys.exit(1)

    codes = lire_liste_codes(fichier_liste)

    if not codes:
        print(f"❌ Erreur: Le fichier '{fichier_liste}' est vide")
        sys.exit(1)

    print(f"📋 {len(codes)} code(s) à générer")
    print()

    # Générer les QR codes
    for i, code in enumerate(codes, 1):
        # Créer un nom de fichier sécurisé
        code_safe = code[:20].replace('/', '_').replace('\\', '_')
        nom_fichier = f"qrcode_{i:03d}_{code_safe}.svg"
        chemin_output = os.path.join(dossier_output, nom_fichier)

        try:
            generer_qrcode_svg(code, chemin_output)
            print(f"✓ [{i}/{len(codes)}] Généré: {nom_fichier}")
            print(f"   Données: {code}")
        except Exception as e:
            print(f"❌ [{i}/{len(codes)}] Erreur pour '{code}': {e}")

    print()
    print(f"✅ Génération terminée! Les fichiers sont dans le dossier '{dossier_output}'")

if __name__ == "__main__":
    main()
