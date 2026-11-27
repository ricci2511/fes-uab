###
# EXERCICIS (excepcions)
# Tots els textos d'entrada es proporcionen per evitar entrada interactiva.
###

# Exercici 1 - Bàsic. Conversió segura de tensions
# Per a cada text de tensions, intenta convertir-lo amb float.
# Captura ValueError i mostra 'Tensió incorrecta' en aquest cas.
# Utilitza else per mostrar la conversió quan sigui correcta.
# Sortida esperada, una línia per entrada: 3.3 / Tensió incorrecta / 0.0.
# Cas límit: '0' és una mesura vàlida.
import math
from pathlib import Path
from tempfile import TemporaryDirectory

# TODO: escriu el bucle i el tractament de ValueError.
def mostrar_tensions(tensions):
    for v in tensions:
        try:
            v_f = float(v)
        except ValueError:
            print("Tensió incorrecta")
        else:
            print(v_f)

# Exercici 2 - Bàsic. Humitat amb contracte
# Defineix validar_humitat(text) que retorni un float finit dins [0, 100].
# Genera ValueError per a text no numèric, valors no finits o fora de rang.
# Utilitza math.isfinite després de convertir el text.
# Entrades: '0', '100', '45.5', '-1', '101', 'nan', 'inf', 'error'.
# Retorns esperats per a les tres primeres: 0.0, 100.0 i 45.5.
# La resta han de produir ValueError, gestionat en les demostracions.
# TODO: defineix la funció i mostra resultats o un missatge de rebuig.
def validar_humitat(text):
    h = float(text)
    if not math.isfinite(h):
        raise ValueError("Humitat ha de ser finita.")
    if h < 0 or h > 100:
        raise ValueError("Humitat fora de rang.")
    return h

# Exercici 3 - Intermedi. Fitxer absent i finalització
# Dins de TemporaryDirectory crea només una ruta a 'absent.txt' amb Path.
# Intenta obrir-la en mode lectura, amb encoding='utf-8'.
# Captura FileNotFoundError i mostra 'Fitxer absent'.
# Utilitza finally per mostrar 'Intent acabat' tant si hi ha error com si no.
# Sortida esperada: Fitxer absent / Intent acabat.
# Segona prova: crea un fitxer temporal que contingui 'T1=21.5' i repeteix.
# Sortida esperada: T1=21.5 / Intent acabat.
# Mantén tots els fitxers dins de la carpeta temporal.
# TODO: importa Path i TemporaryDirectory i prova els dos camins.
def mostrar_fitxer(route):
    try:
        with open(route, encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        print("Fitxer absent")
    else:
        print(content)
    finally:
        print("Intent acabat")

# Exercici 4 - Repte opcional. Filtrar lectures de temperatura
# Defineix filtrar_temperatures(textos) que retorni (valides, rebutjades).
# valides és la llista de floats finits dins del rang simulat [-40, 85] °C.
# rebutjades és el nombre d'entrades que no es poden acceptar.
# Crea una funció validar_temperatura(text) i reutilitza-la al bucle.
# Entrada següent. Retorn esperat: ([-40.0, 21.5, 85.0], 3).
# Amb [] ha de retornar ([], 0). Amb ['nan', 'inf'] ha de retornar ([], 2).
# TODO: captura ValueError per cada lectura i continua amb les següents.
def validar_temperatura(text):
    temp = float(text)
    if not math.isfinite(temp):
        raise ValueError("La temperatura ha de ser finita.")
    if temp < -40 or temp > 85:
        raise ValueError("Temperatura fora del rang simulat.")
    return temp

def filtrar_temperatures(textos):
    valid_temps = []
    discarded = 0
    for txt in textos:
        try:
            t = validar_temperatura(txt)
        except ValueError:
            discarded += 1
        else:
            valid_temps.append(t)
    return valid_temps, discarded

def main():
    # Exercisi 1
    tensions = ["3.3", "avaria", "0"]
    mostrar_tensions(tensions)

    # Exercisi 2
    entrades_humitat = ["0", "100", "45.5", "-1", "101", "nan", "inf", "error"]
    for h in entrades_humitat:
        try:
            print(validar_humitat(h))
        except ValueError:
            print(f'Humitat en format incorrecte: {h}')

    # Exercisi 3
    with TemporaryDirectory() as dir:
        route = Path(dir) / "absent.txt"
        mostrar_fitxer(route)
        with open(route, "w", encoding="utf-8") as f:
            f.write("LLALALALA")
        mostrar_fitxer(route)

    # Exercisi 4
    textos = ["-40", "21.5", "85", "86", "avaria", "nan"]
    print(filtrar_temperatures(textos))

if __name__ == "__main__": main()
