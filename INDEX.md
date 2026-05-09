# Multi-Agent Deliberation Skill - Índice Completo

## 📋 Contenido de la Skill

### Configuración Principal
- **SKILL.md** - Descripción oficial de la skill (para registro en Cowork)
- **README.md** - Documentación de usuario (cómo usar la skill)
- **INDEX.md** - Este archivo

### Scripts de Orquestación (scripts/)
1. **deliberation_orchestrator.py** - Coordinador principal que orquesta todo el proceso
2. **convergence_checker.py** - Detecta cuándo se ha alcanzado consenso real
3. **response_consolidator.py** - Integra las 5 perspectivas en respuesta final

### Documentación Técnica (references/)
1. **ARCHITECTURE.md** - Diseño técnico detallado del sistema
2. **PROMPT_ENGINEERING.md** - Guía para personalizar y optimizar prompts

### Evaluaciones (evals/)
- **evals.json** - 3 casos de prueba para validar la skill

---

## 🚀 Cómo Usar Esta Skill

### Para Usuarios Finales

Simplemente invoca la skill con tu pregunta:

```
Usuario: ¿Cuáles son los mejores lenguajes de programación para startups en 2026?

Skill Auto-Ejecuta:
  1. Invoca 5 agentes especializados
  2. Cada uno investiga independientemente
  3. Debaten y refinen posiciones (múltiples rondas)
  4. Convergen a consenso real
  5. Consolidan respuesta final única

Resultado: Una respuesta profunda, equilibrada y bien fundamentada
```

### Para Desarrolladores

Lee estos archivos en orden:

1. **SKILL.md** - Entiende qué hace la skill
2. **ARCHITECTURE.md** - Comprende el diseño técnico
3. **PROMPT_ENGINEERING.md** - Aprende a personalizar prompts
4. **Scripts** - Examina la implementación actual

---

## 🎯 Los 5 Agentes

| # | Agente | Rol | Focus |
|---|--------|-----|-------|
| 1 | 🎓 **Académico** | Rigor teórico | Papers, estudios peer-reviewed |
| 2 | 💼 **Práctico** | Aplicabilidad | Casos reales, implementación |
| 3 | 📊 **Datos** | Evidencia cuantitativa | Estadísticas, métricas |
| 4 | 🔍 **Crítico** | Validación | Contraargumentos, limitaciones |
| 5 | 🧩 **Sintetizador** | Integración | Convergencia, consenso |

---

## 🔄 Proceso de Deliberación

```
RONDA 1: Investigación Inicial
  └─ Cada agente busca desde su perspectiva
  
RONDA 2: Primer Debate
  └─ Agentes leen respuestas de otros, cuestionan, refinen
  
RONDA 3: Refinamiento
  └─ Convergencia típicamente alcanzada aquí
  
CONSOLIDACIÓN: Respuesta Final
  └─ Las 5 perspectivas se integran en 1 respuesta
```

**Tiempo típico:** 8-15 minutos (multi-ronda es más tiempo, mejor calidad)

---

## ✨ Características Clave

✅ **5 perspectivas especializadas** (no solo una)
✅ **Debate iterativo real** (no simple votación)
✅ **Convergencia garantizada** (consenso verdadero)
✅ **Web search** en cada ronda para evidencia fresca
✅ **Respuesta única consolidada** (fácil de leer)
✅ **Bien fundamentada** (académica, práctica, estadística, crítica, sintética)

---

## 📖 Documentación Recomendada

### Para Entender Rápido
- **README.md** (5 minutos) - Visión general rápida

### Para Usar la Skill
- **README.md** + **SKILL.md** (10 minutos) - Todo lo que necesitas saber

### Para Entender Técnicamente
- **ARCHITECTURE.md** (15 minutos) - Cómo funciona internamente

### Para Personalizar Prompts
- **PROMPT_ENGINEERING.md** (20 minutos) - Cómo ajustar agentes

### Para Debugging
- **ARCHITECTURE.md** sección "Handling Special Cases"
- **PROMPT_ENGINEERING.md** sección "Debugging Prompts"

---

## 🧪 Testing

Casos de prueba incluidos en `evals/evals.json`:

1. **Trabajo remoto** - Pregunta sobre productividad y tendencias
2. **Lenguajes de programación** - Decisión técnica con múltiples factores
3. **Riesgos/beneficios de IA** - Tema controvertido que requiere balance

Ejecuta así:
```bash
python scripts/deliberation_orchestrator.py
```

---

## 🔧 Estructura de Directorios

```
multi-agent-deliberation/
│
├── SKILL.md                          ← Metadata oficial
├── README.md                         ← Documentación usuario
├── INDEX.md                          ← Este archivo
│
├── scripts/
│   ├── deliberation_orchestrator.py  ← Orquestador principal
│   ├── convergence_checker.py        ← Detector de consenso
│   └── response_consolidator.py      ← Consolidador final
│
├── references/
│   ├── ARCHITECTURE.md               ← Diseño técnico
│   └── PROMPT_ENGINEERING.md         ← Personalización de prompts
│
└── evals/
    └── evals.json                    ← 3 casos de prueba
```

---

## 🎓 Conceptos Clave

### Convergencia vs Votación

**Votación (❌ No es lo que hace):**
```
Agente A: Opción X
Agente B: Opción X
Agente C: Opción Y
Agente D: Opción X
Agente E: Opción X
→ Gana X por mayoría
```

**Convergencia (✅ Lo que hace):**
```
Ronda 1: A(X), B(X), C(Y), D(X), E(X)
Ronda 2: C cuestiona Y, ve evidencia sólida para X
         D revisa su posición y ahora también X
Ronda 3: Todos convergen en X (por razones bien pensadas)
→ Consenso donde todos entienden por qué X es mejor
```

### Debate Iterativo Real

Los agentes NO solo presentan posiciones estáticas:

```
Ronda 1: Cada uno investigación independiente
Ronda 2: "Pero espera, el Académico menciona que..."
         "Ah, ese es un punto válido que no había considerado"
         "Buscaré evidencia adicional sobre eso"
Ronda 3: Posiciones refinadas basadas en nueva evidencia
```

---

## 💡 Casos de Uso Ideales

✅ Preguntas complejas que requieren análisis multifacético
✅ Decisiones importantes donde precisión importa
✅ Temas controvertiales donde balance es necesario
✅ Investigación profunda con múltiples fuentes
✅ Cuando necesitas estar seguro de que consideraste todo

❌ Preguntas simples ("¿Cuál es la capital de Francia?")
❌ Cuando necesitas respuesta instantánea (toma 8-15 minutos)
❌ Cuando el presupuesto de tokens es muy limitado (5x agentes)

---

## 🚀 Próximos Pasos

1. **Lee SKILL.md** - Entiende qué es
2. **Lee README.md** - Entiende cómo usar
3. **Examina los scripts** - Ve la implementación
4. **Personaliza prompts** - Usa PROMPT_ENGINEERING.md
5. **Ejecuta evals** - Prueba con casos de prueba
6. **Integra en Cowork** - Instala como skill oficial

---

**Creado: Mayo 2026**
**Status:** Listo para testing e iteración
**Próxima fase:** Evaluación con usuarios y refinamiento basado en feedback
