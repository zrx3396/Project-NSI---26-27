"""Compartiments du corps et disposition de leurs plateformes."""

LARGEUR = 800
HAUTEUR = 600

NIVEAUX = [
    {
        "nom": "Les poumons",
        "couleur": (39, 78, 105),
        "plateformes": [(0, 550, 800, 50), (150, 450, 150, 18), (370, 365, 150, 18), (590, 450, 140, 18)],
        "maladies": [(250, 510), (500, 325)],
    },
    {
        "nom": "L'intestin",
        "couleur": (105, 69, 48),
        "plateformes": [(0, 550, 800, 50), (100, 440, 130, 18), (300, 350, 150, 18), (540, 430, 170, 18)],
        "maladies": [(180, 400), (380, 310), (620, 390)],
    },
    {
        "nom": "La circulation sanguine",
        "couleur": (112, 43, 62),
        "plateformes": [(0, 550, 800, 50), (180, 430, 130, 18), (390, 330, 130, 18), (590, 430, 130, 18)],
        "maladies": [(230, 390), (440, 290), (640, 390)],
    },
    {
        "nom": "Le cerveau — foyer de la maladie",
        "couleur": (71, 58, 112),
        "plateformes": [(0, 550, 800, 50), (100, 450, 140, 18), (330, 380, 140, 18), (560, 450, 150, 18), (390, 270, 130, 18)],
        "maladies": [(170, 410), (400, 340), (620, 410), (450, 230)],
    },
]
