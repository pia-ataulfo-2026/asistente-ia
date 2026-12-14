"""Conexión con Claude. Si no hay clave en .env, responde en modo prueba (sin gastar)."""
import os

from dotenv import load_dotenv

load_dotenv()                                   # lee el fichero .env y lo pone en las variables de entorno
CLAVE = os.getenv("ANTHROPIC_API_KEY", "")
MODELO = os.getenv("MODELO", "claude-haiku-5-5")
MODO_PRUEBA = CLAVE == "" or CLAVE.startswith("pega-aqui")


def leer_personalidad(ruta="personalidad.md"):
    with open(ruta, encoding="utf-8") as f:
        return f.read()


def responder(historial):
    """historial: lista de mensajes {"role": "user"|"assistant", "content": texto}."""
    if MODO_PRUEBA:
        ultimo = historial[-1]["content"]
        return f"(modo prueba, sin clave) Me has escrito: «{ultimo}». Pon tu clave en .env para hablar con Claude."

    import anthropic                            # solo se importa si hay clave
    cliente = anthropic.Anthropic(api_key=CLAVE)
    respuesta = cliente.messages.create(
        model=MODELO,
        max_tokens=400,                         # límite de longitud: protege el saldo de 2 $
        system=leer_personalidad(),
        messages=historial,
    )
    return respuesta.content[0].text
