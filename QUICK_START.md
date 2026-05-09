# 🚀 Quick Start - Multi-Agent Deliberation V2

## ¡5 minutos para comenzar!

### 1. Instalación (30 segundos)
```bash
# Los scripts ya están listos en:
# scripts/deliberation_orchestrator_v2.py
# scripts/quality_evaluator.py
# scripts/bias_analyzer.py
# scripts/response_formatter.py

# Solo importa lo que necesites
```

### 2. Ejemplo Más Básico (1 minuto)
```python
from scripts.deliberation_orchestrator_v2 import run_deep_deliberation, Tone

# Tu pregunta
question = "¿Cuáles son los mejores lenguajes de programación para startups?"

# Ejecutar análisis profundo
result = run_deep_deliberation(question, tone=Tone.EXECUTIVE)

# Ver resultados
print(result['executive_summary'])
```

**Resultado:** Respuesta profunda en 10-15 minutos ✓

---

## 🎯 Los 3 Casos de Uso Más Comunes

### CASO 1: Necesitas respuesta RÁPIDO ⚡
```python
from scripts.deliberation_orchestrator_v2 import run_quick_deliberation

result = run_quick_deliberation(
    "¿Deberíamos entrar a este mercado?",
    tone=Tone.EXECUTIVE
)
# ⏱ 2 minutos
# 📋 Respuesta concisa para decisión rápida
```

### CASO 2: Necesitas análisis PROFUNDO 🔬
```python
from scripts.deliberation_orchestrator_v2 import run_deep_deliberation, Tone

result = run_deep_deliberation(
    "¿Cuáles son los riesgos de X tecnología?",
    tone=Tone.ACADEMIC
)
# ⏱ 10-15 minutos
# 📚 Análisis exhaustivo con citas y referencias
```

### CASO 3: Necesitas análisis PERSONALIZADO 🎯
```python
from scripts.deliberation_orchestrator_v2 import run_with_context

result = run_with_context(
    question="¿Es viable nuestro producto?",
    context_documents=[
        "market_research.pdf",
        "financial_projections.xlsx",
        "competitor_analysis.doc"
    ],
    custom_agents=None  # Usa los 5 estándar
)
# ⏱ 12 minutos
# 🎯 Análisis específico a tu situación
```

---

## 📊 Los 3 Tonos Disponibles

### EXECUTIVE (Para CEOs) 💼
```python
from scripts.deliberation_orchestrator_v2 import Tone

result = run_deep_deliberation(question, tone=Tone.EXECUTIVE)
# → Conciso, profesional
# → 3 puntos clave
# → 3 recomendaciones
# → Ideal para decidir rápido
```

### ACADEMIC (Para Investigadores) 🎓
```python
result = run_deep_deliberation(question, tone=Tone.ACADEMIC)
# → Rigorous, citado
# → Methodology clara
# → Limitaciones documentadas
# → Ideal para publicar o investigar
```

### LAYMAN (Para Público General) 👥
```python
result = run_deep_deliberation(question, tone=Tone.LAYMAN)
# → Simple, sin jargon
# → Analogías y ejemplos
# → Fácil de entender
# → Ideal para explicar a no-expertos
```

---

## 🎨 Los 3 Formatos Disponibles

### NARRATIVE (Párrafos) 📖
```python
from scripts.deliberation_orchestrator_v2 import Format

formatter.format_response(..., format_style=Format.NARRATIVE)
# Texto continuo, fluido
# Mejor para lectura profunda
```

### BULLET_POINTS (Puntos Clave) 📌
```python
formatter.format_response(..., format_style=Format.BULLET_POINTS)
# Puntos cortos y claros
# Mejor para scannear rápido
```

### COMPARISON_TABLE (Tabla) 📊
```python
formatter.format_response(..., format_style=Format.COMPARISON_TABLE)
# Comparación lado a lado
# Mejor para evaluar opciones
```

---

## 💎 Las 3 Mejoras Más Potentes

### 1. Agente Juez (Automático) ⚖️
```python
result = run_deep_deliberation(question)
# Automáticamente:
# - 5 agentes debaten
# - Juez evalúa todas las respuestas
# - Elige la mejor (no por votación, por calidad)

# Ver resultado ganador
print(result['best_agent'])      # El agente ganador
print(result['judge_score'])     # Su puntuación (0-100%)
```

### 2. Quality Scoring (Automático) 📊
```python
result = run_deep_deliberation(question)

# Ver puntuación de calidad en 8 dimensiones
quality = result['quality_report']
for dimension, score in quality.dimension_scores.items():
    lower, upper = quality.confidence_intervals[dimension]
    print(f"{dimension}: {score:.0%} [{lower:.0%} - {upper:.0%}]")

# Sabes exactamente en qué confiar
```

### 3. Análisis de Sesgo (Automático) 🧠
```python
result = run_deep_deliberation(question)

# Ver sesgos detectados
biases = result['bias_analysis']
for bias_type, analysis in biases.items():
    if analysis['detected']:
        print(f"⚠ {bias_type}: {analysis['severity']}")
        print(f"  Recomendación: {analysis['recommendation']}")

# Transparencia sobre limitaciones
```

---

## 🎓 Ejemplo Completo (2 minutos)

```python
#!/usr/bin/env python3
"""
Ejemplo completo: Análisis de viabilidad de startup
"""

from scripts.deliberation_orchestrator_v2 import (
    run_with_context,
    Tone,
    Format,
    Mode,
    DeliberationOrchestrator
)

# Opción 1: Simple (recomendado para comenzar)
result = run_deep_deliberation(
    question="¿Es viable una startup en fintech?",
    tone=Tone.EXECUTIVE
)

print(result['executive_summary'])
print("\n" + "="*80 + "\n")
print(f"Puntuación de calidad: {result['quality_report']['overall_score']:.0%}")
print(f"Sesgos detectados: {len([b for b in result['bias_analysis'].values() if b['detected']])}")

# ─────────────────────────────────────────────────────────────

# Opción 2: Avanzada (con personalización)
custom_agents = [
    {"name": "VC Investor", "emoji": "💰", "role": "investment viability"},
    {"name": "Founder", "emoji": "🚀", "role": "founder perspective"},
    {"name": "Market Analyst", "emoji": "📊", "role": "market TAM"},
    {"name": "Tech Skeptic", "emoji": "🔍", "role": "technical risks"},
    {"name": "Business Strategist", "emoji": "📈", "role": "execution path"},
]

result = run_with_context(
    question="¿Es viable nuestra startup de AI?",
    context_documents=[
        "pitch_deck.pdf",
        "financial_model.xlsx",
        "market_research.doc"
    ],
    custom_agents=custom_agents
)

print("ANÁLISIS PERSONALIZADO A TU SITUACIÓN")
print(result['executive_summary'])

# ─────────────────────────────────────────────────────────────

# Opción 3: Con guidance del usuario (interactivo)
orchestrator = DeliberationOrchestrator(
    mode=Mode.INTERACTIVE,
    user_interactive=True,
    tone=Tone.ACADEMIC
)

result = orchestrator.run("¿Cómo evolucionar nuestro producto?")
# → En Ronda 2, el sistema pregunta qué aspectos refinar
# → El usuario guía el debate
# → Ronda 3 incorpora la guidance

print(result['complete_analysis'])
```

---

## ✅ Checklist: Tu Primer Análisis

- [ ] Lee IMPROVEMENTS.md (10 min) para entender las mejoras
- [ ] Copia el "Ejemplo Completo" arriba
- [ ] Sustituye la pregunta por la tuya
- [ ] Ejecuta el script
- [ ] Observa los resultados
- [ ] Lee la calidad y análisis de sesgos
- [ ] Prueba con diferente tono (EXECUTIVE/ACADEMIC/LAYMAN)
- [ ] Experimenta con formato (NARRATIVE/BULLET_POINTS/TABLE)
- [ ] ¡Úsalo en decisiones reales!

---

## 🔥 Comandos Rápidos

```python
# RÁPIDO - 2 minutos
from scripts.deliberation_orchestrator_v2 import run_quick_deliberation
run_quick_deliberation("tu pregunta")

# PROFUNDO - 10-15 minutos
from scripts.deliberation_orchestrator_v2 import run_deep_deliberation
run_deep_deliberation("tu pregunta")

# INTERACTIVO - Con guidance
from scripts.deliberation_orchestrator_v2 import DeliberationOrchestrator, Mode
orch = DeliberationOrchestrator(mode=Mode.INTERACTIVE, user_interactive=True)
orch.run("tu pregunta")

# PERSONALIZADO - Con tus documentos
from scripts.deliberation_orchestrator_v2 import run_with_context
run_with_context("tu pregunta", context_documents=[...])
```

---

## 📚 Documentos Recomendados

### Para entender qué es y qué hace
1. **README.md** (5 min)
2. **IMPROVEMENTS.md** (15 min)

### Para implementar
1. **CONTENIDO_FINAL.md** (10 min)
2. **Scripts en carpeta scripts/** (explorar y entender)

### Para personalizar y avanzar
1. **references/ARCHITECTURE.md** (20 min)
2. **references/PROMPT_ENGINEERING.md** (20 min)

---

## 🎯 Próximo Paso

**Ahora ejecuta tu primer análisis:**

```python
from scripts.deliberation_orchestrator_v2 import run_deep_deliberation

result = run_deep_deliberation(
    "¿Cuáles son los mejores lenguajes de programación para startups en 2026?"
)

print(result['executive_summary'])
```

**¡Eso es todo! El resto lo maneja la skill automáticamente.** ✓

---

## ❓ Preguntas Frecuentes

**P: ¿Cuánto tiempo toma?**
R: 2 min (rápido), 10-15 min (profundo), 15-20 min (interactivo)

**P: ¿Necesito hacer algo durante la ejecución?**
R: Solo en modo INTERACTIVE. En QUICK/DEEP es automático.

**P: ¿Puedo usar mis propios agentes?**
R: Sí, pasa `custom_agents=[...]` a cualquier función

**P: ¿Qué documentos soporta?**
R: PDF, XLSX, DOC, TXT

**P: ¿Cuál es la diferencia QUICK vs DEEP?**
R: QUICK = respuesta rápida, 1 ronda
DEEP = análisis exhaustivo, 3+ rondas con debate

**P: ¿Cómo sé si la respuesta es confiable?**
R: Mira el quality_report (% en cada dimensión) y bias_analysis

---

## 🚀 ¡Bienvenido!

**Acabas de obtener acceso a un sistema de análisis multi-perspectiva de clase empresarial.**

Úsalo para:
✅ Decisiones importantes
✅ Investigaciones profundas
✅ Análisis de temas complejos
✅ Validación de múltiples perspectivas
✅ Documentación profesional

**¡Que disfrutes!** 🎉

---

**v2 - Multi-Agent Deliberation**
*Ready to use - Mayo 2026*
