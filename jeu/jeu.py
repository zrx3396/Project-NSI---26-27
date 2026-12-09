"""Boucle de jeu et affichage des niveaux."""

import sys
import pygame

from jeu.niveaux import HAUTEUR, LARGEUR, NIVEAUX

BLANC = (245, 245, 245)
NOIR = (25, 25, 30)
VERT = (90, 210, 145)
ROUGE = (235, 75, 85)


class Joueur:
    def __init__(self):
        self.rect = pygame.Rect(35, 490, 34, 48)
        self.vitesse_y = 0
        self.au_sol = False

    def deplacer(self, touches, plateformes):
        vitesse_x = 5
        dx = (touches[pygame.K_RIGHT] or touches[pygame.K_d]) * vitesse_x
        dx -= (touches[pygame.K_LEFT] or touches[pygame.K_q] or touches[pygame.K_a]) * vitesse_x
        self.rect.x += dx
        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(LARGEUR, self.rect.right)

        self.vitesse_y = min(self.vitesse_y + 0.65, 12)
        self.rect.y += round(self.vitesse_y)
        self.au_sol = False
        for plateforme in plateformes:
            if self.rect.colliderect(plateforme) and self.vitesse_y >= 0:
                self.rect.bottom = plateforme.top
                self.vitesse_y = 0
                self.au_sol = True

        if self.rect.top > HAUTEUR:
            self.rect.topleft = (35, 490)
            self.vitesse_y = 0


def lancer_jeu():
    pygame.init()
    ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
    pygame.display.set_caption("Mission santé — soigner le patient")
    horloge = pygame.time.Clock()
    police = pygame.font.Font(None, 30)
    grande_police = pygame.font.Font(None, 54)

    index_niveau = 0
    joueur = Joueur()
    maladies = []
    plateformes = []
    etat = "titre"

    def charger_niveau(index):
        nonlocal maladies, plateformes
        niveau = NIVEAUX[index]
        plateformes = [pygame.Rect(*p) for p in niveau["plateformes"]]
        maladies = [pygame.Rect(x, y, 34, 34) for x, y in niveau["maladies"]]
        joueur.rect.topleft = (35, 490)
        joueur.vitesse_y = 0

    charger_niveau(index_niveau)
    actif = True
    while actif:
        horloge.tick(60)
        for evenement in pygame.event.get():
            if evenement.type == pygame.QUIT:
                actif = False
            elif evenement.type == pygame.KEYDOWN:
                if evenement.key == pygame.K_ESCAPE:
                    actif = False
                elif etat == "titre" and evenement.key in (pygame.K_RETURN, pygame.K_SPACE):
                    etat = "jeu"
                elif etat == "jeu" and evenement.key in (pygame.K_UP, pygame.K_w, pygame.K_z, pygame.K_SPACE):
                    if evenement.key != pygame.K_SPACE and joueur.au_sol:
                        joueur.vitesse_y = -13
                    elif evenement.key == pygame.K_SPACE:
                        # Le soin élimine les germes à proximité du personnage.
                        zone_soin = joueur.rect.inflate(100, 70)
                        maladies = [m for m in maladies if not zone_soin.colliderect(m)]
                elif etat == "victoire" and evenement.key == pygame.K_RETURN:
                    actif = False

        niveau = NIVEAUX[index_niveau]
        ecran.fill(niveau["couleur"])

        if etat == "titre":
            titre = grande_police.render("MISSION SANTÉ", True, BLANC)
            ecran.blit(titre, titre.get_rect(center=(LARGEUR // 2, 205)))
            lignes = ["Le patient est malade : traverse son corps", "et soigne chaque foyer d'infection !", "", "Entrée pour commencer • Échap pour quitter"]
            for i, ligne in enumerate(lignes):
                texte = police.render(ligne, True, BLANC)
                ecran.blit(texte, texte.get_rect(center=(LARGEUR // 2, 285 + i * 38)))
        elif etat == "jeu":
            touches = pygame.key.get_pressed()
            joueur.deplacer(touches, plateformes)
            for plateforme in plateformes:
                pygame.draw.rect(ecran, (205, 190, 160), plateforme, border_radius=5)
            for maladie in maladies:
                pygame.draw.circle(ecran, ROUGE, maladie.center, 17)
                pygame.draw.circle(ecran, (255, 170, 120), maladie.center, 7)

            # La sortie s'ouvre quand toutes les maladies du compartiment sont soignées.
            sortie = pygame.Rect(748, 475, 32, 75)
            couleur_sortie = VERT if not maladies else (90, 90, 100)
            pygame.draw.rect(ecran, couleur_sortie, sortie, border_radius=6)
            pygame.draw.rect(ecran, (75, 205, 255), joueur.rect, border_radius=8)

            nom = police.render(niveau["nom"], True, BLANC)
            aide = police.render("Déplacement : ← → / A-D   Saut : ↑ / W / Z   Soin : Espace", True, BLANC)
            compteur = police.render(f"Foyers restants : {len(maladies)}", True, BLANC)
            ecran.blit(nom, (20, 18))
            ecran.blit(aide, (20, 52))
            ecran.blit(compteur, (20, 88))

            if not maladies and joueur.rect.colliderect(sortie):
                index_niveau += 1
                if index_niveau >= len(NIVEAUX):
                    etat = "victoire"
                else:
                    charger_niveau(index_niveau)
        else:
            titre = grande_police.render("Patient soigné !", True, VERT)
            texte = police.render("Tous les foyers de maladie ont été éliminés. Entrée pour quitter.", True, BLANC)
            ecran.blit(titre, titre.get_rect(center=(LARGEUR // 2, 250)))
            ecran.blit(texte, texte.get_rect(center=(LARGEUR // 2, 320)))

        pygame.display.flip()

    pygame.quit()
    sys.exit()
