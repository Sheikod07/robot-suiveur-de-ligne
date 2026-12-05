# Algorithme croisement

import robot
import time

while True:
    oeil_G , oeil_D = robot.sensor() # Que voient les yeux ? blanc -> True, noir -> False

    if oeil_G == True and oeil_D == True :
        robot.speed(100,100) # les deux moteurs a 100%

    if oeil_G == True and oeil_D == False :
        robot.speed(100,0) # 100% a gauche 0% a droite

    if oeil_G == False and oeil_D == True :
        robot.speed(0,100) # 0% a gauche 100% a droite

    if oeil_G == False and oeil_D == False :
        robot.speed(100,100) # Modification : avance a 100% au croisement 

        time.sleep(0.1) # attend 0.1 secondes