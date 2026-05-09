# Arquitectura Técnica - Multi-Agent Deliberation

## Visión General

La skill Multi-Agent Deliberation orquesta un sistema donde 5 agentes especializados colaboran para producir una respuesta de alta calidad a través de deliberación iterativa.

## Componentes Principales

### 1. Orquestador Principal (`deliberation_orchestrator.py`)

**Responsabilidad:** Coordinar todo el proceso

```python
def run_deliberation(user_question, max_iterations=None):
    # 1. Inicializar agentes
    # 2. Ronda 1: Búsqueda inicial (paralelo)
    # 3. Loop: Debate iterativo hasta convergencia
    # 4. Consolidación final
    # 5. Retornar respuesta única
```

**Flujo:**

```
Usuario pregunta
    ↓
Inicializar 5 agentes
    ↓
RONDA 1: Investigación paralela
  ├─ Académico: web search académico
  ├─ Práctico: web search práctico
  ├─ Datos: web search estadístico
  ├─ Crítico: web search crítico
  └─ Sintetizador: web search sintético
    ↓
RONDA 2+: Debate iterativo
  └─ Para cada agente:
      ├─ Lee respuestas de otros 4
      ├─ Refina su posición
      ├─ Cuestiona puntos débiles
      └─ Adapta basándose en evidencia
    ↓
Check convergencia
  ├─ Sí → Consolidar y retornar
  └─ No → Siguiente ronda (hasta max_iterations)
```

### 2. Detector de Convergencia (`convergence_checker.py`)

**Responsabilidad:** Evaluar si se ha alcanzado consenso real

**Criterios de Convergencia:**

```python
criteria = {
    "fundamental_agreement": bool,      # Todos de acuerdo en puntos clave
    "no_major_contradictions": bool,    # Sin conflictos irresueltos
    "integrated_perspective": bool,     # Perspectiva balanceada
    "sufficient_iterations": bool,      # Mínimo 2 rondas completadas
}
```

**Lógica:**

```python
def check_convergence(agents_responses, iteration):
    # Analizar contenido de cada respuesta
    # Buscar solapamiento en conclusiones principales
    # Verificar que se han abordado contradicciones
    # Confirmar que hay síntesis integrada
    # Retornar: (converged: bool, reason: str)
```

### 3. Consolidador de Respuesta (`response_consolidator.py`)

**Responsabilidad:** Integrar 5 perspectivas en 1 respuesta cohesiva

**Pasos:**

1. **Extracción de puntos clave** de cada perspectiva
2. **Resolución de tensiones** entre perspectivas
3. **Identificación de complementariedades**
4. **Creación de narrativa unificada**
5. **Producción de respuesta final**

**Estructura de salida:**

```
┌─ Pregunta original
├─ Perspectiva Académica
├─ Perspectiva Práctica
├─ Perspectiva Cuantitativa
├─ Perspectiva Crítica
├─ Síntesis Integradora
├─ Conclusión Consensuada
└─ Recomendaciones
```

## Sistema de Prompts

### Template Genérico para Agentes

```python
AGENT_PROMPT_TEMPLATE = """
You are the {AGENT_NAME} Agent. Your role is to {AGENT_ROLE}.

Your responsibilities:
1. {Responsibility 1}
2. {Responsibility 2}
3. {Responsibility 3}

When responding in the debate:
- {Debate instruction 1}
- {Debate instruction 2}

Current question: {user_question}
Other agents' previous responses: {other_responses}
Current debate round: {iteration}
"""
```

### Roles Especializados

| Agente | Instrucción Clave |
|--------|------------------|
| Académico | "Busca papers peer-reviewed. Cita fuentes formales." |
| Práctico | "Busca casos reales. Enfócate en implementación." |
| Datos | "Busca estadísticas. Interpreta números correctamente." |
| Crítico | "Cuestiona supuestos. Busca contraargumentos." |
| Sintetizador | "Busca convergencia. Integra perspectivas." |

## Flujo de Datos

### Estructura de `agents_responses`

```python
agents_responses = {
    "Academic Analyst": {
        "round": 1,
        "position": "...",
        "confidence": 0.8,
        "citations": ["source1", "source2"],
    },
    "Practical Specialist": {
        "round": 1,
        "position": "...",
        "confidence": 0.7,
        "examples": ["case1", "case2"],
    },
    # ... otros agentes
}
```

### Actualización por Ronda

```
Ronda 1: agents_responses["Agent"]["round"] = 1
Ronda 2: agents_responses["Agent"]["round"] = 2
Ronda 3: agents_responses["Agent"]["round"] = 3
...
```

## Integración con Cowork/Claude Code

### Invocación de Agentes

```python
# Cada agente es un subagente independiente
for agent in AGENTS:
    response = invoke_subagent(
        prompt=AGENT_PROMPTS[agent],
        question=user_question,
        context=current_debate_state,
        tools=["web_search"]
    )
    agents_responses[agent["name"]] = response
```

### Web Search Integration

Cada agente utiliza web search para investigar:

```python
# Académico
web_search("peer-reviewed studies on {topic}")

# Práctico
web_search("real cases {topic} implementation")

# Datos
web_search("statistics {topic} 2025 2026")

# Crítico
web_search("limitations drawbacks {topic}")

# Sintetizador
web_search("consensus expert opinion {topic}")
```

## Criterios de Parada

El debate continúa hasta que se cumple **CUALQUIERA** de:

1. **Convergencia alcanzada** (4 criterios met)
2. **Max iterations alcanzado** (default: None = sin límite)
3. **Timeout del sistema** (seguridad)

## Evaluación de Calidad

### Métricas de Convergencia

- **Agreement Score**: % de puntos donde los 5 agentes coinciden
- **Integration Score**: Qué tan bien se integran las perspectivas
- **Resolution Score**: Cuántos conflictos se han resuelto
- **Stability Score**: Si las posiciones están estables (no cambian más)

## Manejo de Casos Especiales

### Si no hay consenso después de N rondas

```python
if not converged and iteration >= max_iterations:
    # Opción 1: Retornar respuesta con mayores diferencias
    # Opción 2: Invocar agente árbitro para decisión final
    # Opción 3: Retornar respuesta parcial con áreas de desacuerdo
```

### Si hay contradiciones irresolubles

```python
if unresolvable_contradiction:
    # Documentar puntos de desacuerdo
    # Explicar por qué persisten
    # Presentar ambas posiciones en respuesta final
```

## Performance Esperado

### Timing

| Fase | Duración | Notas |
|------|----------|-------|
| Ronda 1 (5 agentes paralelo) | 2-3 min | Web search + respuesta inicial |
| Ronda 2 (debate) | 2-3 min | Lectura + refinamiento |
| Ronda 3 (debate) | 2-3 min | Convergencia típicamente aquí |
| Consolidación | 1-2 min | Síntesis final |
| **Total típico** | **8-12 min** | Depende de complejidad |

### Factores que afectan timing

- Complejidad de la pregunta
- Disponibilidad de web search
- Velocidad de convergencia
- Número de rondas requeridas

## Escalabilidad

### Futuras Mejoras

1. **Más agentes** (7, 9, 11): Aumenta perspectivas
2. **Agentes especializados por dominio**: "Agente Finanzas", "Agente Tecnología"
3. **Feedback de usuario**: Guiar debate hacia ciertos ángulos
4. **Memoria compartida**: Referencia debates previos
5. **Votación ponderada**: Agentes con expertise en ciertos temas pesan más

## Testing

Ver `evals.json` para casos de prueba incluidos:

1. Trabajo remoto vs presencial
2. Python vs JavaScript para startups
3. Riesgos y beneficios de IA

### Ejecución de Evals

```bash
python -m scripts.deliberation_orchestrator \
  --question "Tu pregunta aquí" \
  --max-iterations 5 \
  --verbose
```

## Seguridad y Limitaciones

### Consideraciones

- **Riesgo de sesgo**: 5 agentes con mismo modelo base pueden compartir sesgos
- **Tiempo de ejecución**: Multi-ronda es lenta vs. respuesta única
- **Costo**: 5x agentes = 5x tokens/costo
- **Calidad de web search**: Depende de calidad de resultados

### Mitigaciones

- Instrucciones variadas por agente para perspectivas diferentes
- Agente crítico específicamente para cuestionamientos
- Sintetizador para integrar complementariedades
- Consolidador para reconocer puntos de desacuerdo

---

**Documento técnico para implementadores de la skill**
