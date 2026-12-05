# Algorithme suiveur de mur (Main Gauche)

import robot
import time

while True:
    oeil_G, oeil_D = robot.sensor()  # True = blanc, False = noir (mur)

    if oeil_G == True and oeil_D == True:        # Perdu le mur
        robot.speed(20, 100)                     # Tourne léger à gauche
        
    elif oeil_G == False and oeil_D == True:     # Alignement parfait (mur à gauche)
        robot.speed(100, 100)                    # Avance tout droit

    elif oeil_G == False and oeil_D == False:    # Mur en face / angle
        robot.speed(100, -50)                    # Tourne fort à droite

    elif oeil_G == True and oeil_D == False:     # Mur à droite (sécurité)
        robot.speed(100, -50)                    # Tourne à droite pour se remettre parallèle

    time.sleep(0.1)