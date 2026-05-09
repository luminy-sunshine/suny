#!/usr/bin/env python3
"""SUNY: asistente simple con acceso a internet y memoria de nombre."""

from __future__ import annotations

import json
from pathlib import Path
import requests

MEMORY_FILE = Path(__file__).with_name("suny_memory.json")


def load_memory() -> dict:
    if MEMORY_FILE.exists():
        try:
            return json.loads(MEMORY_FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return {}
    return {}


def save_memory(data: dict) -> None:
    MEMORY_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def set_user_name(name: str) -> None:
    memory = load_memory()
    memory["user_name"] = name.strip()
    save_memory(memory)


def get_user_name() -> str | None:
    return load_memory().get("user_name")


def internet_status() -> str:
    """Verifica conectividad a internet haciendo una petición pública."""
    try:
        response = requests.get("https://api.github.com", timeout=5)
        response.raise_for_status()
        return "✅ Tengo acceso a internet."
    except requests.RequestException as exc:
        return f"❌ No pude conectarme a internet: {exc}"


def main() -> None:
    print("Hola, soy SUNY 🤖")
    print(internet_status())

    stored_name = get_user_name()
    if stored_name:
        print(f"Te recuerdo, {stored_name}. ¡Qué bueno verte de nuevo!")
    else:
        print("Aún no sé tu nombre.")

    while True:
        command = input("\nEscribe un comando (nombre/saludo/internet/salir): ").strip().lower()

        if command == "nombre":
            name = input("¿Cómo te llamas?: ").strip()
            if name:
                set_user_name(name)
                print(f"Perfecto, {name}. Ya no se me olvidará tu nombre.")
            else:
                print("No recibí un nombre válido.")

        elif command == "saludo":
            name = get_user_name()
            if name:
                print(f"Hola {name}, soy SUNY. ¿En qué te ayudo?")
            else:
                print("Todavía no me has dicho tu nombre. Usa el comando 'nombre'.")

        elif command == "internet":
            print(internet_status())

        elif command == "salir":
            print("Hasta luego 👋")
            break

        else:
            print("Comando no reconocido.")


if __name__ == "__main__":
    main()
