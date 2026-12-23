# Jarvis (v28)

Asistente de voz en español para Linux Mint, hecho por Joad. Todo funciona en tu PC: oído (Whisper), cerebro (Ollama, qwen2.5:3b), voz (Piper o Kokoro) y lector de pantalla (Tesseract). Solo el clima, si lo pides, consulta wttr.in.

## Qué hace
- Entiende órdenes naturales ("¿me puedes abrir Firefox por favor?").
- Abre y cierra apps con protecciones (no cierra Jarvis ni el sistema).
- Volumen, brillo, música, recordatorios, rutinas, calculadora, dictado y búsqueda de archivos.
- Lee la pantalla y hace clic por texto.
- Aprende tu voz y solo te obedece a ti.
- Pide confirmación por voz y tu contraseña antes de cualquier acción de administrador, y nunca borra el disco ni el sistema.

## Instalar

En una terminal de Linux Mint:

```bash
curl -fsSL https://raw.githubusercontent.com/joadmc/jarvis-asistente/main/instalar_jarvis.sh -o instalar_jarvis.sh
bash instalar_jarvis.sh
```

La primera vez baja unos 7 GB y puede tardar un rato. Después Jarvis aparece en el menú y se abre solo al prender la PC.

## Actualizar desde una versión anterior

Corre el mismo instalador: pone la v28 encima de la que tengas.

## Créditos

Incluye partes adaptadas de OpenUltron y OpenJarvis (Apache 2.0), GLaDOS y Self-Operating Computer (MIT), voz Kokoro (Apache 2.0) y modelo de voz WeSpeaker (CC BY 4.0). Detalles en `NOTICE`.
