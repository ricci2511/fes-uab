###
# EXERCICIS - Fitxers TXT
# Treballa amb rutes rebudes per paràmetre i encoding="utf-8".
# Fes les proves dins de TemporaryDirectory per conservar les dades existents.
###

# Exercici 1 - Bàsic - Desar un missatge
# Implementa desar_missatge(ruta, missatge) i llegir_missatge(ruta).
# Escriu tot el missatge amb mode w i recupera'l amb read().
# Entrada de prova, "Sensor de tensió actiu\n".
# llegir_missatge ha de retornar el mateix text amb el salt final.
# Cas límit, el missatge "" es recupera com "".
from pathlib import Path
from tempfile import TemporaryDirectory

def desar_missatge(ruta, missatge):
   with open(ruta, "w", encoding="utf-8") as f:
       f.write(missatge)

def llegir_missatge(ruta):
    with open(ruta, encoding="utf-8") as f:
        return f.read()

# Exercici 2 - Bàsic - Comptar lectures
# Implementa comptar_lectures(ruta). Compta les línies que no queden buides
# després d'aplicar strip(), sense convertir-les a nombres.
# Contingut inicial, "20.0\n\n21.5\n   \n". Resultat esperat, 2.
# Un fitxer buit ha de donar 0. Si falta, propaga FileNotFoundError.
def comptar_lectures(ruta):
    try:
        with open(ruta, encoding="utf-8") as f:
            count = 0
            for line in f:
                if line.strip(): count += 1
            return count
    except FileNotFoundError:
        print("Fitxer absent")

# Exercici 3 - Intermedi - Recuperar valors vàlids
# Implementa llegir_valides(ruta). Converteix cada línia no buida amb float.
# Si una línia genera ValueError, ignora-la i continua amb la següent.
# El contracte d'aquest exercici només inclou decimals finits o text invàlid.
# Entrada, "20.0\nerror\n\n22.0\n". Sortida, [20.0, 22.0].
# Cas límit, totes les línies invàlides o buides han de retornar [].
def llegir_valides(ruta):
    with open(ruta, encoding="utf-8") as f:
        v = []
        for line in f:
            try:
                v.append(float(line))
            except ValueError:
                continue
        return v

# Exercici 4 - Repte opcional - Registre acumulatiu
# Implementa afegir_esdeveniment(ruta, missatge) amb mode a.
# Cada crida afegeix el missatge i un salt de línia.
# Precondició, el missatge rebut no conté salts de línia.
# Amb un fitxer inicialment absent i les crides amb "Inici" i "Aturada",
# la lectura completa ha de donar "Inici\nAturada\n".
# Repetir "Inici" ha d'afegir una tercera línia, conservant les dues anteriors.
def afegir_esdeveniment(ruta, missatge):
    with open(ruta, 'a', encoding="utf-8") as f:
        f.write(f'{missatge}\n')

# Exercici 5 - Intermedi - Filtrar temperatures
# Implementa filtrar_temperatures(ruta_origen, ruta_desti, llindar).
# Llegeix les temperatures de ruta_origen i desa a ruta_desti només les que
# siguin iguals o superiors al llindar, una per línia i amb un decimal.
# Entrada, "18.5\n25.7\n27.3\n20.5\n" i llindar 25.0.
# La lectura del fitxer de destí ha de donar [25.7, 27.3].
# Si cap temperatura supera el llindar, el fitxer de destí ha d'existir buit.
def filtrar_temperatures(ruta_origen, ruta_desti, llindar):
    valid_temps = llegir_valides(ruta_origen)
    with open(ruta_desti, 'w', encoding="utf-8") as f:
        for t in valid_temps:
            if t >= llindar: f.write(f'{t}\n')

# Exercici 6 - Intermedi - Crear un resum d'un fitxer
# Implementa crear_resum(ruta_origen, ruta_resum).
# Llegeix temperatures i escriu un resum amb aquest format exacte:
# "Nombre de lectures: 4\nMínima: 18.5 °C\nMàxima: 27.3 °C\nMitjana: 23.0 °C\n"
# Entrada, "18.5\n25.7\n27.3\n20.5\n". Arrodoneix la mitjana a un decimal.
# El fitxer buit ha de produir només:
# "Nombre de lectures: 0\nNo hi ha dades per resumir.\n"
def crear_resum(ruta_origen, ruta_resum):
    temps = llegir_valides(ruta_origen)
    with open(ruta_resum, "w", encoding="utf-8") as fitxer:
        fitxer.write(f"Nombre de lectures: {len(temps)}\n")
        if not temps:
            fitxer.write("No hi ha dades per resumir.\n")
            return
        fitxer.write(f"Mínima: {min(temps):.1f} °C\n")
        fitxer.write(f"Màxima: {max(temps):.1f} °C\n")
        fitxer.write(f"Mitjana: {sum(temps)/len(temps):.1f} °C\n")


def main():
    # Exercisi 1
    missatge_inicial = "Sensor de tensió actiu\n"
    with TemporaryDirectory() as dir:
        route = Path(dir) / "sensor.txt"
        desar_missatge(route, missatge_inicial)
        print(llegir_missatge(route))

    # Exercisi 2
    contingut_registre = "20.0\n\n21.5\n   \n"
    with TemporaryDirectory() as dir:
        route = Path(dir) / "registre.txt"
        desar_missatge(route, contingut_registre)
        print(comptar_lectures(route))

    # Exercisi 3
    contingut_amb_error = "20.0\nerror\n\n22.0\n"
    with TemporaryDirectory() as dir:
        route = Path(dir) / "content_amb_err.txt"
        desar_missatge(route, contingut_amb_error)
        print(llegir_valides(route))

    # Exercisi 4
    esdeveniments = ["Inici", "Aturada"]
    with TemporaryDirectory() as dir:
        route = Path(dir) / "appends.txt"
        for e in esdeveniments:
            afegir_esdeveniment(route, e)
        print(repr(llegir_missatge(route)))

    # Exercisi 5
    temperatures_per_filtrar = "18.5\n25.7\n27.3\n20.5\n"
    llindar_temperatures = 25.0
    with TemporaryDirectory() as dir:
        route_or = Path(dir) / "all_temps.txt"
        desar_missatge(route_or, temperatures_per_filtrar)

        route_dest = Path(dir) / "filtered_temps.txt"
        filtrar_temperatures(route_or, route_dest, llindar_temperatures)
        print(repr(llegir_missatge(route_dest)))

    # Exercici 6
    temps_str = "18.5\n25.7\n27.3\n20.5\n"
    with TemporaryDirectory() as dir:
        route_or = Path(dir) / "temps.txt"
        desar_missatge(route_or, temps_str)
        route_dest = Path(dir) / "resum.txt"
        crear_resum(route_or, route_dest)
        print(repr(llegir_missatge(route_dest)))

if __name__ == "__main__": main()
