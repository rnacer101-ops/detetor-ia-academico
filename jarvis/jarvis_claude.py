"""Jarvis por voz con Claude como cerebro (Windows + Python).

Escucha el micrófono, envía lo dicho a Claude y lee la respuesta en voz alta.
La clave se toma de la variable de entorno ANTHROPIC_API_KEY.
"""
import os

import anthropic
import pyttsx3
import speech_recognition as sr

MODEL = "claude-sonnet-5-5"
IDIOMA = "es-ES"  # para portugués europeo: "pt-PT"
PALABRA_CLAVE = "jarvis"
SISTEMA = (
    "Eres Jarvis, un asistente de voz. Responde en el idioma del usuario, "
    "de forma breve y natural, sin listas ni formato Markdown."
)

cliente = anthropic.Anthropic()
voz = pyttsx3.init()
reconocedor = sr.Recognizer()
historial = []


def hablar(texto):
    print(f"Jarvis: {texto}")
    voz.say(texto)
    voz.runAndWait()


def escuchar(fuente):
    audio = reconocedor.listen(fuente, phrase_time_limit=15)
    try:
        return reconocedor.recognize_google(audio, language=IDIOMA).lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError as e:
        print(f"Error del servicio de voz: {e}")
        return ""


def preguntar(texto):
    historial.append({"role": "user", "content": texto})
    respuesta = cliente.messages.create(
        model=MODEL, max_tokens=500, system=SISTEMA, messages=historial[-20:]
    )
    salida = respuesta.content[0].text
    historial.append({"role": "assistant", "content": salida})
    return salida


def main():
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit("Define la variable de entorno ANTHROPIC_API_KEY.")
    with sr.Microphone() as fuente:
        reconocedor.adjust_for_ambient_noise(fuente, duration=1)
        hablar("Jarvis listo. Di mi nombre para empezar.")
        while True:
            dicho = escuchar(fuente)
            if PALABRA_CLAVE not in dicho:
                continue
            orden = dicho.split(PALABRA_CLAVE, 1)[1].strip()
            if not orden:
                hablar("Dime.")
                orden = escuchar(fuente)
            if not orden:
                continue
            if orden in ("salir", "adiós", "adios", "apágate", "apagate"):
                hablar("Hasta luego.")
                break
            hablar(preguntar(orden))


if __name__ == "__main__":
    main()
