---
name: multi-agent-deliberation
description: Invoca 5 agentes especializados que investigan tu pregunta desde diferentes ángulos, debaten iterativamente y convergen a una respuesta consensuada de alta calidad. CON TODAS LAS MEJORAS - Incluye Juez para elegir mejor respuesta, guidance interactivo del usuario, scoring de calidad con intervalos de confianza, modo rápido/profundo, análisis automático de sesgos, personalización de agentes, integración con documentos del usuario, y formateo en múltiples tonos/formatos. Usa esta skill cuando necesites respuestas profundamente investigadas, matizadas y bien fundamentadas. Ideal para preguntas complejas, tomas de decisión importante, análisis de temas controversiales, investigación de tendencias, evaluación de opciones, o cualquier consulta donde múltiples perspectivas especializadas mejoren la calidad final.
compatibility: Requires subagent capability and web search access. Python 3.8+
---

# Multi-Agent Deliberation Skill

## Cuándo usar esta skill

Usa esta skill cuando necesites respuestas de alta calidad que se beneficien de múltiples perspectivas especializadas:

- **Preguntas complejas** que requieren análisis desde varios ángulos
- **Decisiones importantes** donde necesitas considerar factores académicos, prácticos y estadísticos
- **Investigación profunda** sobre temas donde la evidencia viene de diversas fuentes
- **Análisis de tendencias** o evaluación de opciones
- **Temas controversiales** donde diferentes perspectivas ayudan a llegar a conclusiones sólidas

## Cómo funciona

La skill invoca 5 agentes especializados que trabajarán conjuntamente:

### Los 5 Agentes

1. **Analista Académico** 🎓
   - Busca papers, estudios científicos, fuentes formales
   - Enfoque en rigor teórico y evidencia académica
   - Cita investigaciones y fuentes confiables

2. **Especialista Práctico** 💼
   - Busca casos reales, ejemplos concretos, lecciones aprendidas
   - Enfoque en aplicabilidad y resultados del mundo real
   - Considera experiencia práctica y contexto

3. **Analista de Datos** 📊
   - Busca estadísticas, investigaciones cuantitativas, métricas
   - Enfoque en números, tendencias, validación empírica
   - Utiliza datos para respaldar argumentos

4. **Crítico Analítico** 🔍
   - Valida argumentos, busca contraargumentos y limitaciones
   - Enfoque en evaluar la solidez de cada afirmación
   - Identifica supuestos débiles y aspectos no cubiertos

5. **Sintetizador** 🧩
   - Busca puntos de convergencia, consensos, opiniones expertas
   - Enfoque en integrar diferentes perspectivas
   - Identifica áreas de acuerdo y desacuerdo

### El Proceso de Deliberación

1. **Búsqueda Inicial** (Ronda 1)
   - Cada agente realiza web searches desde su perspectiva
   - Redactan respuestas iniciales basadas en sus hallazgos
   - Comparten sus respuestas con el grupo

2. **Debate Iterativo** (Rondas 2+)
   - Los agentes leen las respuestas de los demás
   - Cuestionan puntos débiles
   - Ofrecen evidencia contradictoria o complementaria
   - Refinan sus posiciones
   - **Continúa hasta alcanzar consenso real** (convergencia en una posición común)

3. **Consolidación Final**
   - Los agentes convergen a una respuesta única ganadora
   - Se integran los mejores puntos de cada perspectiva
   - Se crea un análisis equilibrado y completo

4. **Entrega**
   - Recibes **solo la respuesta final consensuada**
   - Respuesta clara, bien fundamentada y enriquecida por el debate

## Indicadores de Convergencia

Los agentes sabrán que han llegado a consenso cuando:
- Todos están de acuerdo en los puntos principales
- Las diferencias restantes son detalles no fundamentales
- No hay argumentos fuertes sin refutar
- La respuesta integra elementos valiosos de cada perspectiva

## Ejemplo de Uso

**Pregunta:** "¿Es el trabajo remoto más productivo que el presencial?"

**Lo que sucede:**
- Académico: Busca estudios sobre productividad remota vs presencial
- Práctico: Busca testimonios y casos de empresas que cambieron a remoto
- Datos: Busca estadísticas de productividad, tasas de retención, satisfacción
- Crítico: Valida qué tan generalizables son los estudios y estadísticas
- Sintetizador: Busca consenso en la industria y tendencias

**Resultado:** Una respuesta equilibrada que considera toda la evidencia y llega a conclusiones matizadas

## Notas Importantes

- **Tiempo de respuesta:** El debate iterativo toma más tiempo que una respuesta simple, pero la calidad es significativamente superior
- **Profundidad:** Cada agente investiga independientemente, evitando sesgos de grupo iniciales
- **Convergencia Real:** No es un simple voto - los agentes realmente cambian de opinión basándose en evidencia sólida

---

## Para el usuario

Cuando uses esta skill, simplemente haz tu pregunta normalmente. La skill se encargará de:
- Invocar los 5 agentes
- Coordinar sus investigaciones
- Facilitar el debate
- Entregar una respuesta consolidada

**Ejemplo:**
```
¿Cuáles son los mejores lenguajes de programación para startups en 2026?
```

La skill invocará los 5 agentes, cada uno investigará desde su perspectiva, debatirán, y recibirás una respuesta única consolidada que integra análisis académico, práctico, estadístico, crítico y de síntesis.
