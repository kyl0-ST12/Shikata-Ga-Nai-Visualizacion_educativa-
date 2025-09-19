#!/usr/bin/python3

import os 
import time 

from colorama import Fore, Style

def shikata_ga_nai(payload: bytes):
    # Clave aleatoria inicial 
    key = os.urandom(1)[0]
    print(Fore.CYAN + f"[+] Clave inicial (k0): {hex(key)}" + Style.RESET_ALL)
    encoded = []

    for i, byte in enumerate(payload):
        # Ejemplo simple de operaciones polimorficas
        step1 = byte ^ key #XOR
        step2 = ((step1 << 1) & 0xFF) | (step1 >> 7) # Reordena el orden de los BYTES para evitar la deteccion
        encoded_byte = (step2 + key) & 0xFF

        encoded.append(encoded_byte)

        # ------ Paso a Paso ------

        print(Fore.YELLOW + f"\n[Iteracion {i+1}]" + Style.RESET_ALL)
        print(f"    Byte original : {hex(byte)} ({chr(byte) if 32 <= byte <= 126 else '.'})")
        print(f"    Clave usada : {hex(key)}")
        print(f"    |-XOR       -> {hex(step1)}")
        print(f"    |-ROL(1)    -> {hex(step2)}") # Mueve todo 1 espacio a la izquierda
        print(Fore.GREEN + f"   |-> {hex(encoded_byte)}" + Style.RESET_ALL)

        # La clave se actualiza al valor codificado (Shikata Ga Nai)
        key = encoded_byte
        time.sleep(0.6)

    print(Fore.MAGENTA + f"\n[+] Resultado Final (payload codificado): " + Style.RESET_ALL)
    print(" ".join(hex(b) for b in encoded))

    # Funcionamiento de el decoder stub (simulacion)
    print(Fore.CYAN + "\n[Decoder stub simulado]:" + Style.RESET_ALL)
    print(" Por cada byte en el payload_codificado:")
    print("     byte = ( (encoded_byte - key) ROR 1 ) ^ key") # El ROR es el contrario al Rol y mueve todo 1 a la Derecha
    print("     key = encoded_byte")

shikata_ga_nai(b"hello")
