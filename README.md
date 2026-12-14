# Asistente IA · repositorio del tutorial de Git y GitHub

Un chat con personalidad hecho con **Streamlit** y la **API de Claude**. Es el proyecto con el que practicamos Git y GitHub en PIA: commits, ramas, conflictos, pull requests y trabajo con asistentes de programación.

## Ponerlo en marcha

```bash
git clone https://github.com/pia-ataulfo-2026/asistente-ia.git
cd asistente-ia
python -m venv .venv
# Windows:  .venv\Scripts\activate      Linux/Mac:  source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # Windows: copy .env.example .env
# abre .env y pega la clave que te ha dado el profesor
streamlit run app.py
```

Sin clave también funciona: el asistente responde en **modo prueba** con mensajes fijos y no gasta nada.

## Estructura

| Fichero | Qué hace |
|---|---|
| `app.py` | la interfaz: el chat en el navegador |
| `llm.py` | la conexión con Claude (o el modo prueba si no hay clave) |
| `personalidad.md` | el *prompt de sistema*: quién es el asistente y cómo habla |
| `equipo.md` | la lista de la clase: cada uno añade su línea en el tutorial |
| `.env.example` | plantilla de la configuración secreta (la de verdad, `.env`, **nunca** se sube) |

## Reglas del repositorio

1. Nadie trabaja directamente en `main`: rama, commit, push y pull request.
2. La clave de la API va en `.env`, que está en `.gitignore`. Si alguna vez se sube por error, avisa al profesor para cambiarla.
3. Mensajes de commit en presente y diciendo qué hace el cambio: `Añadir saludo inicial`, no `cambios`.
