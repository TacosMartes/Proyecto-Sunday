"""Asistente sencillo en Python: responde, recuerda y ayuda con tareas simples."""
import json, os, datetime, random

ARCHIVO = "memoria.json"

def cargar():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, encoding="utf-8") as f:
            return json.load(f)
    return {"nombre": None, "notas": []}

def guardar(memoria):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(memoria, f, ensure_ascii=False, indent=2)

def responder(texto, memoria):
    t = texto.lower().strip()
    if "hola" in t:
        nombre = memoria["nombre"] or ""
        return f"¡Hola{', ' + nombre if nombre else ''}! ¿En qué te ayudo?"
    if t.startswith("me llamo "):
        memoria["nombre"] = texto[9:].strip().capitalize()
        guardar(memoria)
        return f"Encantado, {memoria['nombre']}. Lo recordaré."
    if "hora" in t:
        return "Son las " + datetime.datetime.now().strftime("%H:%M") + "."
    if "fecha" in t or "día es" in t:
        return "Hoy es " + datetime.date.today().strftime("%d/%m/%Y") + "."
    if t.startswith("recuerda que "):
        memoria["notas"].append(texto[13:].strip())
        guardar(memoria)
        return "Apuntado."
    if "qué recuerdas" in t or "que recuerdas" in t:
        return "Recuerdo: " + ("; ".join(memoria["notas"]) if memoria["notas"] else "todavía nada.")
    if "chiste" in t:
        return random.choice([
            "¿Por qué los pájaros no usan Facebook? Porque ya tienen Twitter.",
            "¿Qué le dice un semáforo a otro? No me mires, me estoy cambiando.",
        ])
    if t in ("adiós", "adios", "salir"):
        return None
    return "No sé responder a eso todavía, pero estoy aprendiendo."

def main():
    memoria = cargar()
    print("Asistente listo. Escribe 'salir' para terminar.")
    while True:
        texto = input("Tú: ")
        respuesta = responder(texto, memoria)
        if respuesta is None:
            print("Asistente: ¡Hasta luego!")
            break
        print("Asistente:", respuesta)

if __name__ == "__main__":
    main()
