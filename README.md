# Robot suiveur de ligne autonome

Projet réalisé dans le cadre de l'UE **UL1PY001 — Lumière et images** (Sorbonne Université).  
L'objectif est de concevoir la chaîne électronique d'acquisition et de commande d'un robot mobile pré-assemblé, puis de programmer en Python son déplacement autonome sur des parcours complexes (suivi de ligne, croisement en « 8 » et sortie de labyrinthe).

---

## Architecture matérielle & électronique

Le système embarqué sur plaquette de prototypage (*breadboard*, alimentée en **5 V** par le boîtier de contrôle) repose sur trois étages :

1. **Détection optique (Les capteurs) :**  
   Deux photorésistances (**PR1** et **PR2**) placées sous le châssis et éclairées par des LED blanches mesurent la lumière réfléchie par le sol :
   * **Sur papier blanc :** réflexion élevée $\rightarrow$ résistance faible ($1{,}52\text{ k}\Omega$ pour PR1, $1{,}06\text{ k}\Omega$ pour PR2).
   * **Sur ligne noire :** absorption élevée $\rightarrow$ résistance forte ($15{,}0\text{ k}\Omega$ pour PR1, $10{,}8\text{ k}\Omega$ pour PR2).

2. **Conversion résistance / tension :**  
   Montage en pont diviseur de tension avec des résistances fixes de $10\text{ k}\Omega$ ($R_1, R_2$), permettant d'obtenir une tension supérieure à $2{,}5\text{ V}$ sur le noir ($4{,}37\text{ V}$ et $3{,}30\text{ V}$) et inférieure à $2{,}5\text{ V}$ sur le blanc ($2{,}03\text{ V}$ et $0{,}87\text{ V}$).

3. **Comparaison et commande (LM358) :**  
   Un circuit intégré double amplificateur opérationnel **LM358** compare la tension de chaque capteur à une tension de référence $V_{\text{ref}} = 2{,}5\text{ V}$ :
   * **Blanc ($V_{\text{capteur}} < V_{\text{ref}}$) :** sortie à $5\text{ V}$ $\rightarrow$ moteur actif.
   * **Noir ($V_{\text{capteur}} > V_{\text{ref}}$) :** sortie à $0\text{ V}$ $\rightarrow$ moteur arrêté.

---

## Programmation Python & Algorithmes

Le pilotage logiciel est réalisé en **Python** via une liaison série USB (`pyserial`) en s'appuyant sur le module matériel `robot` fourni dans le cadre de l'UE :
* `robot.sensor()` : renvoie `(oeil_G, oeil_D)` sous forme de booléens (`True` = blanc, `False` = noir).
* `robot.speed(gauche, droite)` : commande la vitesse de chaque moteur entre `-100` et `100`.

### 1. Suivi de ligne classique
* **Les deux capteurs sur blanc :** le robot avance tout droit (`speed(100, 100)`).
* **Un capteur détecte le noir :** arrêt de la roue correspondante pour corriger la trajectoire.

### 2. Challenge 1 — Franchissement d'un croisement (circuit en « 8 »)
Sur une intersection, les deux capteurs détectent simultanément du noir (`oeil_G == False` et `oeil_D == False`). Au lieu d'arrêter le robot, le programme maintient l'avance (`speed(100, 100)`) pour traverser le croisement sans interruption.

### 3. Challenge 2 — Résolution d'un labyrinthe (règle de la main gauche)
Le robot longe en permanence la paroi noire située à sa gauche :
* **Paroi à gauche (`False`, `True`) :** avance tout droit (`speed(100, 100)`).
* **Perte de la paroi (`True`, `True`) :** virage léger à gauche (`speed(20, 100)`) pour retrouver la ligne.
* **Obstacle frontal / angle (`False`, `False`) :** rotation rapide à droite (`speed(100, -50)`).

---

## Contenu du dépôt

* `Compte_rendu_Robot_suiveur_de_ligne.pdf` : rapport complet détaillant les schémas électriques, les mesures expérimentales et les extraits de code.
* `*.py` : scripts Python correspondant aux différents défis de navigation (suivi simple, croisement et labyrinthe).

---

## Technologies & Outils

* **Langage :** Python 3
* **Bibliothèques :** `pyserial`, `opencv-python`, `time` (ainsi que l'API locale `robot` fournie pour le matériel)
* **Environnement :** JupyterLab
* **Électronique :** Breadboard, LM358, photorésistances, LED, résistances[cite: 6, 7, 8, 9, 10, 11, 12, 13, 14]
