# Veille immobilière – BTS PI & Bachelor Immobilier

Veille proposée par Christine Chemin, intervenante et référente de la filière immobilière au sein des écoles ESARC et ESG Immobilier.

Site : https://christine-chemin.github.io/veille-immo/

## Fonctionnement

- `index.html` : la page du site (menu, rubriques, photo de saison avec fenêtres cliquables).
- `data.enc.json` : le contenu de la veille, chiffré (AES-256-GCM, clé dérivée du code d'accès). Sans le code, il est illisible.
- `saisons/` : les photos de saison (hiver, printemps, été, automne), libres de droits (Pexels, Unsplash). Les crédits s'affichent sur le site.
- `outils/crypt.py` : script de chiffrement et de déchiffrement utilisé par la mise à jour hebdomadaire.

Le contenu est mis à jour automatiquement chaque lundi matin : seul `data.enc.json` change.

## Avertissement

Cette veille a une vocation exclusivement pédagogique et informative. Elle est réalisée à partir de sources publiques, avec l'aide d'outils d'intelligence artificielle. Elle ne constitue ni un conseil juridique, fiscal, financier ou immobilier. Toute information doit être vérifiée auprès des sources officielles avant utilisation.
