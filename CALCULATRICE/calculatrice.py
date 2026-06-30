import pygame
import ctypes
import math
import re
import sys

pygame.init()

#creation fenetre
fenetre = pygame.display.set_mode((700,850),pygame.NOFRAME)
pygame.display.set_caption("calculatrice")
##rendre transparant
hwnd = pygame.display.get_wm_info()["window"]
ctypes.windll.user32.SetWindowLongW(
    hwnd, -20,
    ctypes.windll.user32.GetWindowLongW(hwnd, -20) | 0x80000
)
ctypes.windll.user32.SetLayeredWindowAttributes(hwnd, 0x000000, 0, 0x1)
##charger l'image
calculatrice = pygame.image.load("calculatrice.png").convert_alpha()
calculatrice = pygame.transform.scale(calculatrice, (800,900))
#decalage
decalage = 0


# Police
police = pygame.font.SysFont("Segoe UI", 40)
police_croix = pygame.font.SysFont("Segoe UI", 20)

# pour le temps de pression
touche_pressee = None
temps_pression = 0

# ce que l'utilisateur tape
expression = ""
resultat = ""

#les touches
def charger(nom, taille):
    img = pygame.image.load(nom).convert_alpha()
    return pygame.transform.scale(img, taille)

taille_btn = (480, 450)
espacement_x = 95  # distance entre boutons horizontalement
espacement_y = 70   # distance entre boutons verticalement
debut_x =150        # x du premier bouton
debut_y = 260       # y du premier bouton

touches = [
    # Ligne 1
    {"label": "2nd",      "image": charger("2nd.png", taille_btn),       "x": debut_x,                 "y": debut_y,                "offset": 0},
    {"label": "deg",      "image": charger("deg.png", taille_btn), "image_rad": charger("rad.png", taille_btn),      "x": debut_x + espacement_x,  "y": debut_y,                "offset": 0},
    {"label": "sin(",      "image": charger("sin.png", taille_btn), "image_2nd": charger("sinn.png", taille_btn),      "x": debut_x + espacement_x*2,"y": debut_y,                "offset": 0},
    {"label": "cos(",      "image": charger("cos.png", taille_btn), "image_2nd": charger("coss.png", taille_btn),      "x": debut_x + espacement_x*3,"y": debut_y,                "offset": 0},
    {"label": "tan(",      "image": charger("tan.png", taille_btn), "image_2nd": charger("tann.png", taille_btn),      "x": debut_x + espacement_x*4,"y": debut_y,                "offset": 0},

    # Ligne 2
    {"label": "^(",   "image": charger("x expo.png", taille_btn),    "x": debut_x,"y": debut_y + espacement_y, "offset": 0},
    {"label": "log(",      "image": charger("log.png", taille_btn),       "x": debut_x + espacement_x,  "y": debut_y + espacement_y, "offset": 0},
    {"label": "ln(",       "image": charger("ln.png", taille_btn),        "x": debut_x + espacement_x*2,"y": debut_y + espacement_y, "offset": 0},
    {"label": "(",        "image": charger("(.png", taille_btn),         "x": debut_x + espacement_x*3,"y": debut_y + espacement_y, "offset": 0},
    {"label": ")",        "image": charger(").png", taille_btn),         "x": debut_x + espacement_x*4,"y": debut_y + espacement_y, "offset": 0},

    # Ligne 3
    {"label": "√(",   "image": charger("racine.png", taille_btn),    "x": debut_x,                 "y": debut_y + espacement_y*2,"offset": 0},
    {"label": "⁻¹",  "image": charger("1 sur x.png", taille_btn),  "x": debut_x + espacement_x,  "y": debut_y + espacement_y*2,"offset": 0},
    {"label": "π",       "image": charger("pi.png", taille_btn),        "x": debut_x + espacement_x*2,"y": debut_y + espacement_y*2,"offset": 0},
    {"label": "%", "image": charger("pourcent.png", taille_btn),  "x": debut_x + espacement_x*3,"y": debut_y + espacement_y*2,"offset": 0},
    {"label": "e",     "image": charger("expo.png", taille_btn),      "x": debut_x + espacement_x*4,"y": debut_y + espacement_y*2,"offset": 0},

    # Ligne 4
    {"label": "7",        "image": charger("7.png", taille_btn),         "x": debut_x,                 "y": debut_y + espacement_y*3,"offset": 0},
    {"label": "8",        "image": charger("8.png", taille_btn),         "x": debut_x + espacement_x,  "y": debut_y + espacement_y*3,"offset": 0},
    {"label": "9",        "image": charger("9.png", taille_btn),         "x": debut_x + espacement_x*2,"y": debut_y + espacement_y*3,"offset": 0},
    {"label": "supri",    "image": charger("supri.png", taille_btn),     "x": debut_x + espacement_x*3,"y": debut_y + espacement_y*3,"offset": 0},
    {"label": "c",        "image": charger("c.png", taille_btn),         "x": debut_x + espacement_x*4,"y": debut_y + espacement_y*3,"offset": 0},

    # Ligne 5
    {"label": "4",        "image": charger("4.png", taille_btn),         "x": debut_x,                 "y": debut_y + espacement_y*4,"offset": 0},
    {"label": "5",        "image": charger("5.png", taille_btn),         "x": debut_x + espacement_x,  "y": debut_y + espacement_y*4,"offset": 0},
    {"label": "6",        "image": charger("6.png", taille_btn),         "x": debut_x + espacement_x*2,"y": debut_y + espacement_y*4,"offset": 0},
    {"label": "x",     "image": charger("fois.png", taille_btn),      "x": debut_x + espacement_x*3,"y": debut_y + espacement_y*4,"offset": 0},
    {"label": "÷",     "image": charger("divi.png", taille_btn),      "x": debut_x + espacement_x*4,"y": debut_y + espacement_y*4,"offset": 0},

    # Ligne 6
    {"label": "1",        "image": charger("1.png", taille_btn),         "x": debut_x,                 "y": debut_y + espacement_y*5,"offset": 0},
    {"label": "2",        "image": charger("2.png", taille_btn),         "x": debut_x + espacement_x,  "y": debut_y + espacement_y*5,"offset": 0},
    {"label": "3",        "image": charger("3.png", taille_btn),         "x": debut_x + espacement_x*2,"y": debut_y + espacement_y*5,"offset": 0},
    {"label": "+",        "image": charger("+.png", taille_btn),         "x": debut_x + espacement_x*3,"y": debut_y + espacement_y*5,"offset": 0},
    {"label": "-",        "image": charger("-.png", taille_btn),         "x": debut_x + espacement_x*4,"y": debut_y + espacement_y*5,"offset": 0},

    # Ligne 7
    {"label": "0",        "image": charger("0.png", taille_btn),         "x": debut_x,                 "y": debut_y + espacement_y*6,"offset": 0},
    {"label": ".",  "image": charger(",.png", taille_btn),         "x": debut_x + espacement_x,  "y": debut_y + espacement_y*6,"offset": 0},
    {"label": "10^(",  "image": charger("10 expo.png", taille_btn),   "x": debut_x + espacement_x*2,"y": debut_y + espacement_y*6,"offset": 0},
    {"label": "!","image": charger("factoriel.png", taille_btn), "x": debut_x + espacement_x*3,"y": debut_y + espacement_y*6,"offset": 0},
    {"label": "=",        "image": charger("=.png", taille_btn), "x": debut_x + espacement_x*4,"y": debut_y + espacement_y*6,"offset": 0},

    {"label": "gauche", "image": charger("f_gauche.png", (60, 40)), "x": 490, "y": 240, "offset": 0, "zone": (0, 0, 50, 50)},
    {"label": "droite", "image": charger("f_droite.png", (60, 40)), "x": 550, "y": 240, "offset": 0, "zone": (0, 0, 50, 50)},

]
LIMITE = 10**40
#CALCULS
def calculer(expr,mode_rad):
    try:
        if not mode_rad:
            expr = re.sub(r'sin\(([^()]*)\)', r'sin(math.radians(\1))', expr)
            expr = re.sub(r'cos\(([^()]*)\)', r'cos(math.radians(\1))', expr)
            expr = re.sub(r'tan\(([^()]*)\)', r'tan(math.radians(\1))', expr)
        # Remplacements
        expr = expr.replace("√(", "math.sqrt(")
        expr = expr.replace("sin(", "math.sin(")
        expr = expr.replace("cos(", "math.cos(")
        expr = expr.replace("tan(", "math.tan(")
        expr = expr.replace("10^(", "10**(")
        expr = expr.replace("^(", "**(")
        expr = expr.replace("x", "*")
        expr = expr.replace("÷", "/")
        expr = re.sub(r'(\d)e', r'\1*math.e', expr)
        expr = expr.replace("e", "math.e")
        expr = re.sub(r'sin⁻¹\(([^()]*)\)', r'math.degrees(math.asin(\1))', expr)
        expr = re.sub(r'cos⁻¹\(([^()]*)\)', r'math.degrees(math.acos(\1))', expr)
        expr = re.sub(r'tan⁻¹\(([^()]*)\)', r'math.degrees(math.atan(\1))', expr)
        expr = re.sub(r'(\d)\(', r'\1*(', expr)
        expr = re.sub(r'(\d)π', r'\1*π', expr)
        expr = expr.replace("π", "math.pi")
        expr = re.sub(r'(\d)e', r'\1*e', expr)
        expr = re.sub(r'(\d)(sin|cos|tan|log|ln|√)', r'\1*\2', expr)
        expr = expr.replace(")(", ")*(")
        expr = re.sub(r'(\d+\.?\d*)%', r'(\1/100)', expr)
        expr = re.sub(r'(\d+)!', r'math.factorial(\1)', expr)
        expr = expr.replace("⁻¹", "**(-1)")
        expr = expr.replace("log(", "math.log10(")
        expr = expr.replace("ln(", "math.log(")
        #print("EXPR:", expr)
        resultat = eval(expr)

        if isinstance(resultat, (int, float)) and abs(resultat) > LIMITE:
            return "∞"
        if isinstance(resultat, float):
            resultat = round(resultat, 10)
        if isinstance(resultat, float) and resultat.is_integer():
            resultat = int(resultat)
        return str(resultat)
    except OverflowError:
        return "∞"
    except:
        return "Erreur"
#conditions sur les touches
mode_2nd = False
mode_rad = False

#condition sur la fenetre et affichage
while True:


    for event in pygame.event.get():
        # fermer la fenetre%£
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if pygame.Rect(565, 45, 30, 30).collidepoint(event.pos):
                pygame.quit()
                sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            for touche in touches:
                if touche["label"] in ["gauche", "droite"]:
                    zone = pygame.Rect(touche["x"] + 10, touche["y"], 40, 40)
                else:
                    zone = pygame.Rect(touche["x"] + 16, touche["y"] + 25, 67, 45)
                if zone.collidepoint(event.pos):
                    touche["offset"] = 5
                    touche_pressee = touche
                    temps_pression = pygame.time.get_ticks()


                    if touche["label"] == "2nd":
                        if not mode_rad:
                            mode_2nd = not mode_2nd
                    elif touche["label"] == "deg":
                        if not mode_2nd:
                            mode_rad = not mode_rad
                    else:
                        if mode_2nd and touche.get("image_2nd"):
                            if touche["label"] == "sin(":
                                expression += "sin⁻¹("
                            elif touche["label"] == "cos(":
                                expression += "cos⁻¹("
                            elif touche["label"] == "tan(":
                                expression += "tan⁻¹("
                            else:
                                expression += touche["label"]
                            #mode_2nd = False  # 2nd se désactive après utilisation
                        else:
                            if touche["label"] == "supri":
                                blocs = ["sin⁻¹(", "cos⁻¹(", "tan⁻¹(", "sin(", "cos(", "tan(", "log(", "ln(", "√(",
                                         "10^(", "^(","⁻¹"]
                                efface = False
                                for bloc in blocs:
                                    if expression.endswith(bloc):
                                        expression = expression[:-len(bloc)]
                                        efface = True
                                        decalage = min(decalage, max(0, len(expression) - 1))
                                        break
                                if not efface:
                                    expression = expression[:-1]
                                    decalage = min(decalage, max(0, len(expression) - 1))
                            elif touche["label"] == "c":
                                expression = ""
                                resultat = ""
                                decalage = 0
                            elif touche["label"] == "gauche":
                                decalage = max(0, decalage - 1)
                            elif touche["label"] == "droite":
                                decalage = min(len(expression) - 1, decalage + 1)
                            elif touche["label"] == "=":
                                resultat = calculer(expression,mode_rad)
                            else:
                                expression += touche["label"]

    #noir = transparent chaque fois
    fenetre.fill((0, 0, 0))
    # Coller la calculatrice chaque fois
    fenetre.blit(calculatrice, (0, 0))
    #écran
    ecran_rect = pygame.Rect(175, 95, 440, 130)
    fenetre.set_clip(ecran_rect)
    txt = police.render(expression[decalage:], True, (80, 40, 40))
    fenetre.blit(txt, (185, 130))

    txt_resultat = police_croix.render(resultat, True, (80, 40, 40))
    fenetre.blit(txt_resultat, (160 + 440 - txt_resultat.get_width() - 10, 195))

    #fenetre.blit(txt, (175 + 440 - txt.get_width() - 10, 130))
    fenetre.set_clip(None)
    #pygame.draw.rect(fenetre, (255, 0, 0), (175,95, 440, 130), 2)

    # Bouton fermer
    pygame.draw.circle(fenetre, (255, 100, 100), (580, 60), 15)
    x_texte = police.render("x", True, (255, 255, 255))
    fenetre.blit(x_texte, (570, 28))
    # Remettre à 0 après 150 millisecondes
    if touche_pressee and pygame.time.get_ticks() - temps_pression > 150:
        touche_pressee["offset"] = 0
        touche_pressee = None

    #touches dessiner chaque fois
    for touche in touches:
        if mode_2nd and touche.get("image_2nd"):
            fenetre.blit(touche["image_2nd"], (touche["x"], touche["y"] + touche["offset"]))
        elif touche["label"] == "deg" and mode_rad:
            fenetre.blit(touche["image_rad"], (touche["x"], touche["y"] + touche["offset"]))
        else:
            fenetre.blit(touche["image"], (touche["x"], touche["y"] + touche["offset"]))

        if touche["label"] == "2nd" and mode_rad:
            croix = police_croix.render("x", True, (255, 0, 0))
            fenetre.blit(croix, (touche["x"] + 60, touche["y"] + 25))
        if touche["label"] == "deg" and mode_2nd:
            croix = police_croix.render("x", True, (255, 0, 0))
            fenetre.blit(croix, (touche["x"] + 70, touche["y"] + 25))
        # ligne temporaire pour voir les zones
        #pygame.draw.rect(fenetre, (255, 0, 0), pygame.Rect(touche["x"] + 16, touche["y"] + 25, 67, 45), 2)
        #pygame.draw.rect(fenetre, (255, 0, 0), pygame.Rect(500, 240, 40, 40), 2)
        #pygame.draw.rect(fenetre, (255, 0, 0), pygame.Rect(560, 240, 40, 40), 2)
    #affiche le tout
    pygame.display.flip()
