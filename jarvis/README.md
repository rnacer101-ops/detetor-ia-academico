# Jarvis por voz con Claude

## Instalación (Windows)
```
pip install -r requirements.txt
setx ANTHROPIC_API_KEY "tu_clave"   # cierra y abre la terminal después
python jarvis_claude.py
```
Si `pip install PyAudio` falla: `pip install pipwin` y luego `pipwin install pyaudio`.

## Uso
Di "Jarvis, ¿qué hora es en Tokio?" y responderá por voz. Di "Jarvis, salir" para cerrar.

## Unir con tu Jarvis existente
Mueve tu lógica propia (comandos, abrir programas, etc.) a una función y llámala en
`main()` antes de `preguntar(orden)`; lo que no reconozca tu código, lo responde Claude.
