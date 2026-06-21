# -*- coding: utf-8 -*-
import random, sys, os, time, names

# Colores ANSI
V = "\033[92;1m"
R = "\033[91;1m"
A = "\033[96;1m"
Y = "\033[93;1m"
RESET = "\033[0m"

def efecto_escribir(texto, velocidad=0.015):
    for char in texto:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(velocidad)
    print()

def cuadro_mensaje(mensaje):
    linea = "═" * (len(mensaje) + 2)
    print(A + "╔" + linea + "╗")
    print(A + "║ " + V + mensaje + A + " ║")
    print(A + "╚" + linea + "╝")

def banner():
    os.system('clear')
    print(V + "===============================================================")
    print(A + r"""  ____ ____  _____ ____   ___   __   _____ 
 / ___|  _ \|__  /| ___| / _ \ / /_ |___  |
| |   | |_) | / / |___ \| (_) | '_ \   / / 
| |___|  _ < / /_  ___) |\__, | (_) | / /  
 \____|_| \_/_/___|____/   /_/ \___/ /_/   """)
    print(Y + "                    GENERADOR DE NOMBRES v2.0          ")
    print(V + "===============================================================")

def banner_final():
    print(A + "\n===============================================================")
    print(Y + r"""  _____ ____  ___ _____ _   _ ____  ____  
 |  ___|  _ \|_ _| ____| \ | |  _ \/ ___| 
 | |_  | |_) || ||  _| |  \| | | | \___ \ 
 |  _| |  _ < | || |___| |\  | |_| |___) |
 |_|   |_| \_\___|_____|_| \_|____/|____/ 
  ____   ____ ___  _   _  ____  _      
 / ___| / ___/ _ \| | | |/ ___|| |     
 \___ \| |  | | | | | | | |  _ | |     
  ___) | |__| |_| | |_| | |_| || |___  
 |____/ \____\___/ \___/ \____||_____| """)
    print(A + "===============================================================\n")

def main():
    start_time = time.time()
    banner()
    efecto_escribir(Y + "Inicializando sistema de generacion inteligente...", 0.015)
    try:
        cant = int(input(A + "¿Cuantos nombres deseas generar? (10-100000): " + RESET))
        print("\n" + V + "1. Solo Hombres\n2. Solo Mujeres\n3. Ambos (Mixto)")
        gen = input(A + "Elige una opcion (1-3): " + RESET)
        print("\n" + V + "1. Formato Capitalizado (Ej: Samuel)\n2. TODO MAYUSCULAS      (Ej: SAMUEL)\n3. todo minusculas      (Ej: samuel)\n4. Letras Mezcladas     (Ej: sAmUeL)\n5. Usar todos los ejemplos al azar")
        fmt = input(A + "Elige un estilo de formato (1-5): " + RESET)
        nom_arch = input(A + "Nombre para tu archivo (Ej: nombres): " + RESET) or "nombres"
    except: return

    efecto_escribir(V + "[+] Procesando y estructurando base de datos...", 0.01)
    
    # Barra de progreso de 1 segundo
    for i in range(101):
        completado = i * 30 // 100
        bloques = V + "█" * completado
        fondo = RESET + "░" * (30 - completado)
        sys.stdout.write(f"\rProgreso: [{bloques}{fondo}] {V}{i}%")
        sys.stdout.flush()
        time.sleep(0.01)

    print("\n\n")
    cuadro_mensaje("Procesando y Guardando...")

    lista = []
    for _ in range(cant):
        genero = 'male' if gen == '1' else 'female' if gen == '2' else random.choice(['male', 'female'])
        n = names.get_first_name(gender=genero)
        
        estilo = fmt
        if estilo == "5": estilo = random.choice(["1", "2", "3", "4"])
        
        if estilo == "1": n = n.capitalize()
        elif estilo == "2": n = n.upper()
        elif estilo == "3": n = n.lower()
        elif estilo == "4": n = "".join(random.choice([c.upper(), c.lower()]) for c in n)
        lista.append(n)

    ruta = "/sdcard/nombres"
    if not os.path.exists(ruta): os.makedirs(ruta)
    arch = os.path.join(ruta, nom_arch + ".txt")
    
    with open(arch, "w", encoding="utf-8") as f:
        f.write("\n".join(lista))
    
    end_time = time.time()
    tiempo_total = round(end_time - start_time, 2)
    
    print(Y + f"  Archivo guardado en: {arch}")
    print(V + f"  [Proceso Completado Exitosamente en {tiempo_total} segundos]" + RESET)
    
    banner_final()

if __name__ == "__main__": main()
