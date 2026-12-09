# Mission santé : jeu de plateforme 2D

Petit jeu de plateforme en Python/Pygame : le joueur parcourt plusieurs compartiments du corps pour soigner un patient malade et éliminer les foyers d'infection.

## Compartiments / niveaux

1. Les poumons
2. L'intestin
3. La circulation sanguine
4. Le cerveau, où se trouve le foyer final

Chaque niveau contient des plateformes, des foyers de maladie à soigner et une sortie qui ne s'ouvre qu'une fois le compartiment nettoyé.

## Lancer le jeu

```bash
python -m pip install -r requirements.txt
python main.py
```

## Commandes

- **Flèches gauche/droite** ou **A/D** : se déplacer
- **Flèche haut**, **W** ou **Z** : sauter
- **Espace** : soigner les foyers proches
- **Échap** : quitter

Le projet est organisé en modules : `jeu/jeu.py` contient la boucle de jeu et les règles, et `jeu/niveaux.py` décrit les compartiments et leurs plateformes.
