"""
Juego del Impostor (consola)

Diseñado para ejecutarse en PyCharm o en terminal.

Fase 1:
- Cada jugador agrega hasta 10 personajes/palabras y una pista para cada una.

Fase 2:
- Se elige una palabra secreta al azar de todas las registradas.
- A un jugador se le asigna el rol de impostor.
- El impostor NO ve la palabra secreta.
- Los demás jugadores sí ven la palabra y una pista asociada.
"""

from __future__ import annotations

import random
from dataclasses import dataclass

MAX_PALABRAS_POR_JUGADOR = 10


@dataclass
class Entrada:
    palabra: str
    pista: str
    autor: str


def pedir_entero(mensaje: str, minimo: int = 1) -> int:
    while True:
        dato = input(mensaje).strip()
        if not dato.isdigit():
            print("⚠️ Ingresa un número válido.")
            continue
        numero = int(dato)
        if numero < minimo:
            print(f"⚠️ El número debe ser mayor o igual a {minimo}.")
            continue
        return numero


def fase_1_cargar_contenido(jugadores: list[str]) -> list[Entrada]:
    print("\n=== FASE 1: CARGA DE PERSONAJES/PALABRAS ===")
    print(f"Cada jugador puede cargar entre 1 y {MAX_PALABRAS_POR_JUGADOR} palabras con pista.\n")

    entradas: list[Entrada] = []

    for jugador in jugadores:
        print(f"Turno de {jugador}")
        cantidad = pedir_entero(
            f"¿Cuántas palabras quieres agregar (1-{MAX_PALABRAS_POR_JUGADOR})? ", minimo=1
        )
        while cantidad > MAX_PALABRAS_POR_JUGADOR:
            print(f"⚠️ Máximo permitido: {MAX_PALABRAS_POR_JUGADOR}.")
            cantidad = pedir_entero(
                f"Reingresa la cantidad (1-{MAX_PALABRAS_POR_JUGADOR}): ", minimo=1
            )

        for i in range(1, cantidad + 1):
            while True:
                palabra = input(f"  Palabra #{i}: ").strip()
                if palabra:
                    break
                print("  ⚠️ La palabra no puede estar vacía.")

            while True:
                pista = input(f"  Pista para '{palabra}': ").strip()
                if pista:
                    break
                print("  ⚠️ La pista no puede estar vacía.")

            entradas.append(Entrada(palabra=palabra, pista=pista, autor=jugador))

        print()

    return entradas


def revelar_info_privada(jugador: str, rol: str, entrada: Entrada | None) -> None:
    print("\n" + "=" * 55)
    print(f"Turno privado de: {jugador}")
    print("(Pide a los demás que no miren la pantalla)")
    input("Presiona ENTER para revelar tu información...")

    if rol == "IMPOSTOR":
        print("\n🕵️ Tu rol es: IMPOSTOR")
        print("No conoces la palabra secreta. Improvisa sin delatarte.")
    else:
        print("\n✅ Tu rol es: INOCENTE")
        print(f"Palabra secreta: {entrada.palabra}")
        print(f"Pista: {entrada.pista}")

    input("\nPresiona ENTER para ocultar tu información y pasar al siguiente jugador...")
    print("\n" * 40)


def fase_2_jugar(jugadores: list[str], entradas: list[Entrada]) -> None:
    print("=== FASE 2: JUEGO ===")
    print("Se asignará una palabra secreta y un impostor aleatorio.\n")

    impostor = random.choice(jugadores)
    entrada_secreta = random.choice(entradas)

    for jugador in jugadores:
        rol = "IMPOSTOR" if jugador == impostor else "INOCENTE"
        revelar_info_privada(jugador, rol, entrada_secreta)

    print("\n🎮 ¡Comienza la ronda!")
    print("Reglas sugeridas:")
    print("1) Cada jugador dice una frase relacionada con la palabra.")
    print("2) El impostor intenta encajar sin conocerla.")
    print("3) Luego todos votan quién creen que es el impostor.")
    print(f"\n(Info final para moderador) Impostor real: {impostor}")
    print(f"(Info final para moderador) Palabra secreta: {entrada_secreta.palabra}")


def main() -> None:
    print("🕵️‍♂️ JUEGO DEL IMPOSTOR - Versión consola")
    print("Ideal para jugar en grupo desde PyCharm.\n")

    cantidad_jugadores = pedir_entero("¿Cuántos jugadores participarán? ", minimo=3)

    jugadores: list[str] = []
    for i in range(1, cantidad_jugadores + 1):
        while True:
            nombre = input(f"Nombre del jugador {i}: ").strip()
            if not nombre:
                print("⚠️ El nombre no puede estar vacío.")
                continue
            if nombre in jugadores:
                print("⚠️ Ese nombre ya existe. Elige otro.")
                continue
            jugadores.append(nombre)
            break

    entradas = fase_1_cargar_contenido(jugadores)

    if not entradas:
        print("No hay palabras cargadas. Fin del juego.")
        return

    fase_2_jugar(jugadores, entradas)


if __name__ == "__main__":
    main()
