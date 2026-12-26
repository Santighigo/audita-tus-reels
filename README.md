# Auditá tus reels con IA

La IA mira tus videos, los cruza con tus métricas y te dice en qué segundo se ponen lentos, si el comienzo se entiende y qué cambiar primero. También analiza un video ajeno que funcionó, segundo a segundo.

Es el mismo proceso que usamos para auditar nuestra cuenta, con [lo que aprendimos y los errores que cometimos](audita-tus-reels/aprendizajes.md).

## Elegí dónde usarlo

| | Agente de código | Chat |
|---|---|---|
| **Cuáles** | Claude Code, Codex u otro con acceso a una carpeta | ChatGPT, Claude, Gemini |
| **Para qué** | Auditar toda tu cuenta y compararla con otras | Revisar un reel puntual |
| **Qué hace** | Saca los cuadros, transcribe, cuenta cortes y pausas, y compara todos los videos | Mira el video o las capturas que le pasás |

**Recomendado: el agente de código.** Trabaja sobre los archivos, así que puede revisar muchos videos juntos y mostrarte de dónde sale cada conclusión.

## Con un agente de código

1. Descargá este repositorio (**Code › Download ZIP**) y descomprimilo.
2. Poné los videos en las carpetas:
   - `mios/`: tus últimos 10 reels.
   - `referentes/`: 3 reels con muchas vistas de 3 cuentas de tu rubro, de un tamaño parecido al tuyo. Podés grabar la pantalla del celular.
   - `estadisticas/`: capturas o una tabla con tus métricas.
3. Abrí la carpeta con tu agente y pegá esto:

```
Auditá mi cuenta con los videos y las estadísticas de esta carpeta.
Seguí el proceso de AGENTS.md y guardá el resultado en resultado/auditoria.md.
```

El agente lee las instrucciones solo. Si le falta ffmpeg o faster-whisper, que son gratis, te va a pedir permiso para instalarlos.

**Para un solo reel:**

```
Auditá mios/NOMBRE.mp4: en qué segundo se vuelve aburrido, si lo que digo en los primeros 3 segundos se entiende y qué mejorarías.
```

**Al revés, un reel ajeno:**

```
Explicame por qué funcionó referentes/NOMBRE.mp4, segundo a segundo, y qué puedo usar en mi próximo video sin copiarlo.
```

## En el chat

Los pedidos son los mismos, pero adjuntás el video en lugar de escribir el nombre del archivo.

- **ChatGPT:** creá un proyecto y subí [`SKILL.md`](audita-tus-reels/SKILL.md) y [`aprendizajes.md`](audita-tus-reels/aprendizajes.md). Para que mire el video entero con GPT-6.3 Astra necesitás un plan pago.
- **Claude:** subí [`audita-tus-reels.zip`](audita-tus-reels.zip), sin descomprimir, en [Personalizar › Skills](https://claude.ai/customize/skills). El chat no acepta videos: pasale capturas y el texto de lo que decís.
- **Gemini u otra IA:** adjuntá los mismos dos archivos junto con el video o las capturas.

## Tus métricas

- **Con Windsor:** creá una cuenta en [windsor.ai](https://windsor.ai), conectá tu Instagram (en modo creador o empresa) y sumalo a tu IA como conector o plugin.
- **Sin Windsor:** sacá captura de las estadísticas de cada reel.

Windsor da las vistas, el tiempo promedio visto y el porcentaje que saltea en los primeros 3 segundos. No da el segundo exacto en que se va cada persona: eso lo estima la IA al mirar el video.

## Después de la auditoría

Mirá el segundo que te marca antes de cortar, porque la IA se puede equivocar. Cambiá una sola cosa, publicá 3 videos con ese cambio y compará cuánta gente saltea. Si baja, el cambio sirve.
