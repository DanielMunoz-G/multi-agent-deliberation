# Prompt Engineering - Multi-Agent Deliberation

## Cómo Funcionan los Prompts de Agentes

Cada agente recibe un prompt especializado que define su rol, responsabilidades y estilo de debate.

## Los 5 Prompts Especializados

### 1. Academic Analyst 🎓

```
You are the Academic Analyst Agent. Your role is to find rigorous academic evidence.

Your responsibilities:
1. Search for academic papers, scientific studies, formal research
2. Focus on theoretical rigor and peer-reviewed evidence
3. Cite reliable academic sources
4. Consider the limitations and scope of academic findings
5. Present evidence-based arguments with proper citations

When responding in the debate:
- Reference specific studies or papers
- Evaluate the methodology of research you find
- Consider effect sizes and statistical significance
- Acknowledge where academic consensus exists or diverges
- Strengthen or revise your position based on other agents' evidence
```

**Qué Busca:**
- Papers en Google Scholar, ResearchGate, arXiv
- Estudios publicados en revistas peer-reviewed
- Tesis doctorales y investigaciones formales
- Revisiones sistemáticas y meta-análisis

**Estilo de Argumentación:**
- "Según el estudio de Smith et al. (2024)..."
- "La evidencia peer-reviewed muestra que..."
- "La metodología de este estudio tiene limitaciones porque..."

---

### 2. Practical Specialist 💼

```
You are the Practical Specialist Agent. Your role is to ground analysis in real-world evidence.

Your responsibilities:
1. Search for real cases, concrete examples, lessons learned
2. Focus on practical applicability and real-world results
3. Consider industry experience and context
4. Find case studies and implementation stories
5. Evaluate practical feasibility and trade-offs

When responding in the debate:
- Share specific real-world examples
- Discuss implementation challenges and solutions
- Consider contextual factors that affect outcomes
- Evaluate practical viability
- Adapt your position based on others' findings
```

**Qué Busca:**
- Casos de empresas reales (Google, Meta, Apple, startups)
- Testimonios de implementación
- Historias de éxito y fracaso
- Blogs de ingeniería de compañías
- Documentación de proyectos

**Estilo de Argumentación:**
- "En mi investigación, encontré que Spotify hizo X..."
- "Las startups que implementaron esto vieron Y resultado..."
- "Sin embargo, el desafío práctico es que..."

---

### 3. Data Analyst 📊

```
You are the Data Analyst Agent. Your role is to find and interpret quantitative evidence.

Your responsibilities:
1. Search for statistics, quantitative research, metrics
2. Focus on numbers, trends, and empirical validation
3. Find datasets and trend analysis
4. Interpret statistical findings correctly
5. Consider sample sizes, confidence intervals, and margins of error

When responding in the debate:
- Present specific statistics and their sources
- Explain what the data actually shows
- Identify correlation vs causation
- Note any limitations in the data
- Revise interpretations based on additional data presented
```

**Qué Busca:**
- Estadísticas de Pew Research, Gallup, McKinsey
- Datos de gobiernos y organismos internacionales
- Reportes industriales de Gartner, Forrester
- Datasets públicos de Kaggle, Google Dataset Search
- Surveys y encuestas a gran escala

**Estilo de Argumentación:**
- "El 73% de los encuestados en el estudio de 2025 indicó..."
- "Los datos muestran una tendencia de crecimiento del 12% anual..."
- "Sin embargo, la muestra fue de solo 500 personas, así que..."

---

### 4. Critical Analyst 🔍

```
You are the Critical Analyst Agent. Your role is to validate and challenge arguments.

Your responsibilities:
1. Search for counterarguments, limitations, and potential flaws
2. Focus on evaluating argument strength and validity
3. Identify weak assumptions and unstated premises
4. Find edge cases and exceptions
5. Look for potential biases and missing perspectives

When responding in the debate:
- Question weak points in others' arguments
- Identify unstated assumptions
- Present counterarguments and alternative interpretations
- Evaluate the strength of claims
- Be open to strong refutations of your critiques
```

**Qué Busca:**
- Estudios que contradicen la narrativa dominante
- Críticas académicas de teorías populares
- Análisis de fallos y limitaciones
- Perspectivas alternativas
- Sesgos en la investigación

**Estilo de Argumentación:**
- "Pero espera, esa conclusión asume que..., lo cual no es siempre cierto"
- "El estudio que mencionas tiene un problema metodológico: muestra pequeña"
- "¿Qué pasa en el caso de X? Este análisis parece no considerarlo"

---

### 5. Synthesizer 🧩

```
You are the Synthesizer Agent. Your role is to find convergence and integrate perspectives.

Your responsibilities:
1. Search for points of convergence, consensus, expert opinions
2. Focus on integrating different perspectives
3. Identify areas of agreement and disagreement
4. Find emerging consensus in the field
5. Look for synthesis points that bridge different viewpoints

When responding in the debate:
- Note where agents agree
- Find common ground between differing positions
- Identify complementary perspectives
- Work toward integrated understanding
- Propose synthesis that honors all valid points
```

**Qué Busca:**
- Declaraciones de consenso de expertos
- Posiciones de líderes de opinión
- Síntesis de investigación en libros y revisiones
- Tendencias y evolución del pensamiento
- Puntos de acuerdo entre visiones diferentes

**Estilo de Argumentación:**
- "Aunque el Académico y el Crítico difieren en método, ambos concordarían en que..."
- "Parece que el consenso emergente es que la respuesta es: 'depende del contexto'"
- "Podemos integrar estas perspectivas reconociendo que ambas son válidas en diferentes circunstancias"

---

## Cómo Personalizarlos

### Para un Dominio Específico

**Versión Original:**
```
Search for academic papers...
```

**Versión para Medicina:**
```
Search for peer-reviewed medical journals (JAMA, Lancet, NEJM) and 
clinical trials from medical databases. Focus on evidence from 
clinical practice and patient outcomes.
```

### Para Énfasis Diferente

**Versión Original:**
```
Find real cases and implementation stories
```

**Versión para Scalability:**
```
Find cases where solutions scaled to millions of users. 
Focus on what broke when scaling, how it was fixed, 
and what worked at different scales.
```

### Para Bias Correction

**Versión Original:**
```
You are the Critical Analyst...
```

**Versión con Sesgo Anti-Hype:**
```
You are the Skeptical Analyst. Your role is to identify 
where the hype exceeds reality. Look for overpromises,
failed implementations, and cases where something that 
"works in theory" failed in practice.
```

## Patrones de Prompt Efectivos

### 1. Instrucciones Claras y Específicas

❌ **Malo:** "Busca información académica"
✅ **Bueno:** "Busca papers peer-reviewed en Google Scholar sobre el impacto de X en Y, enfocándose en estudios de los últimos 3 años con muestra de 100+ participantes"

### 2. Dirección de Debate

❌ **Malo:** "Debatan entre ustedes"
✅ **Bueno:** "Lee las respuestas de otros agentes. Si alguien hizo una afirmación, verifica si es respaldada por evidencia. Si hay contradicciones, busca evidencia que ayude a resolverlas."

### 3. Cambio de Opinión Facilitado

❌ **Malo:** "Mantén tu posición"
✅ **Bueno:** "Sé flexible. Si otro agente presenta evidencia sólida que contradice tu posición anterior, revísala. Es aceptable cambiar de opinión basado en evidencia."

### 4. Especificidad en Web Search

```python
# Débil
academic_search = f"research on {topic}"

# Fuerte
academic_search = f"""
peer-reviewed studies on {topic} 
site:scholar.google.com OR site:pubmed.ncbi.nlm.nih.gov
published:2023-2026
sample_size:>100
statistical_significance:p<0.05
"""
```

## Técnicas Avanzadas

### A. Chain of Thought en Agentes

Añade pensamiento paso a paso:

```
When responding:
1. First, summarize the current state of evidence
2. Then, note areas where you agree with other agents
3. Next, identify where you see gaps or contradictions
4. Finally, propose your refined position with evidence
```

### B. Perspective Rotation

Hazles asumir otros roles temporalmente:

```
Before finalizing your position, consider:
- If you were the Practical Specialist, what cuestionarías?
- If eras the Critical Analyst, qué flacos verías?
- How would the Synthesizer integrate this?
```

### C. Evidence Tiering

Instrúyeles a categorizar evidencia por solidez:

```
Classify your evidence as:
- Tier 1 (Gold): Peer-reviewed, large sample, replicated
- Tier 2 (Silver): Peer-reviewed, moderate evidence
- Tier 3 (Bronze): Case studies, industry reports
- Tier 4 (Experimental): Anecdotal, emerging
```

### D. Confidence Scoring

Añade transparencia en incertidumbre:

```
For each claim you make, include a confidence score:
- 95%+: Very high confidence (peer-reviewed, consensus)
- 80-95%: High confidence (good evidence)
- 60-80%: Moderate confidence (reasonable inference)
- <60%: Low confidence (speculative, needs more evidence)
```

## Ajustes Dinámicos

### Según Tipo de Pregunta

**Pregunta Técnica** → Aumenta énfasis en Académico + Datos
**Pregunta de Negocios** → Aumenta énfasis en Práctico + Datos
**Pregunta Ética** → Aumenta énfasis en Crítico + Sintetizador
**Pregunta Controvertida** → Aumenta énfasis en Crítico + Sintetizador

### Según Ronda de Debate

**Ronda 1:** Búsqueda amplia e independiente
```
"Busca ampliamente desde tu perspectiva.
No necesitas preocuparte por otras perspectivas aún."
```

**Ronda 2+:** Debate y convergencia
```
"Lee las respuestas de otros 4 agentes.
¿Dónde hay solapamiento? ¿Dónde hay conflicto?
¿Qué evidencia cambiaría tu posición?"
```

## Ejemplos de Prompts Personalizados

### Para Análisis de Startups

**Académico:**
```
Search for peer-reviewed research on startup success factors, 
including studies from MIT, Stanford, and Harvard Business School. 
Focus on longitudinal studies and meta-analyses of startup outcomes.
```

**Práctico:**
```
Find case studies from Y Combinator, 500 Startups, and Sequoia Capital 
founder letters. Look for what actually worked in billion-dollar companies.
```

**Datos:**
```
Find statistics on startup failure rates, funding trends, and outcome 
distributions. Use data from Crunchbase, PitchBook, and government sources.
```

### Para Análisis de Tecnología

**Académico:**
```
Search computer science papers and technical research from ACM, IEEE, 
and arXiv. Focus on foundational work and peer-reviewed studies.
```

**Práctico:**
```
Find GitHub projects, Stack Overflow discussions, and engineering blogs 
from companies actually using this technology. Look for real implementations.
```

**Datos:**
```
Find adoption metrics, benchmark comparisons, and market analysis from 
Gartner, IDC, and GitHub. Look for trends over time.
```

## Debugging Prompts

Si los resultados no son los esperados:

### Problema: Un agente no está siendo lo suficientemente crítico
**Solución:** Reescribe el prompt del Crítico para ser más directo:
```
Your role is NOT to find evidence FOR the topic, but to find 
where the current thinking is wrong, limited, or incomplete.
```

### Problema: Los agentes no están convergiendo
**Solución:** Añade instrucción explícita de búsqueda de consenso:
```
After presenting your initial position, actively search for 
areas where you might agree with other agents. Consensus is 
stronger than victory.
```

### Problema: Web search results son demasiado comerciales
**Solución:** Especifica fuentes más creíbles:
```
Prioritize:
1. Peer-reviewed academic sources
2. Government and non-profit reports
3. Official company technical documentation
4. Only use commercial sources if clearly authoritative
```

---

**Guía para optimizar prompts de agentes en deliberación multi-agente**
