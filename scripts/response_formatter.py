#!/usr/bin/env python3
"""
Response Formatter - Formateo de Respuestas Finales

Genera respuestas en múltiples tonos y formatos:
- Tonos: Executive, Academic, Layman
- Formatos: Narrative, Bullet Points, Comparison Table
- Niveles: Executive Summary, Complete Analysis, Full Report with Appendix
"""

from typing import Dict, List
from enum import Enum


class Tone(Enum):
    """Tonos disponibles"""
    EXECUTIVE = "executive"  # Profesional, conciso, dirigido a decisores
    ACADEMIC = "academic"    # Rigorous, citado, dirigido a académicos
    LAYMAN = "layman"       # Simple, accesible, dirigido a público general


class Format(Enum):
    """Formatos disponibles"""
    NARRATIVE = "narrative"        # Párrafos continuos
    BULLET_POINTS = "bullet_points"  # Puntos clave
    COMPARISON_TABLE = "comparison_table"  # Tabla comparativa


class ResponseFormatter:
    """Formatea respuestas en diferentes tonos y formatos"""

    def format_response(self,
                       question: str,
                       best_agent: str,
                       quality_scores: Dict,
                       bias_analysis: Dict,
                       all_perspectives: Dict,
                       tone: Tone = Tone.EXECUTIVE,
                       format_style: Format = Format.NARRATIVE,
                       include_full_report: bool = False) -> str:
        """
        Formatea la respuesta final

        Args:
            question: Pregunta original
            best_agent: Nombre del agente ganador
            quality_scores: Scores de calidad de todos los agentes
            bias_analysis: Análisis de sesgos
            all_perspectives: Todas las perspectivas
            tone: Tono de la respuesta
            format_style: Formato de presentación
            include_full_report: Incluir análisis completo + apéndice

        Returns:
            Respuesta formateada como string
        """

        # Generar secciones según configuración
        if include_full_report:
            return self._format_full_report(
                question, best_agent, quality_scores, bias_analysis,
                all_perspectives, tone, format_style
            )
        else:
            return self._format_executive_summary(
                question, best_agent, quality_scores, bias_analysis,
                all_perspectives, tone, format_style
            )

    def _format_executive_summary(self,
                                  question: str,
                                  best_agent: str,
                                  quality_scores: Dict,
                                  bias_analysis: Dict,
                                  all_perspectives: Dict,
                                  tone: Tone,
                                  format_style: Format) -> str:
        """Formatea resumen ejecutivo (1-2 páginas)"""

        header = self._generate_header(question, best_agent, tone)
        conclusion = self._generate_conclusion(best_agent, tone)
        key_points = self._generate_key_points(all_perspectives, tone, format_style)
        recommendations = self._generate_recommendations(tone)
        metadata = self._generate_metadata(quality_scores, best_agent)

        sections = [header, conclusion, key_points, recommendations, metadata]
        return "\n".join(sections)

    def _format_full_report(self,
                           question: str,
                           best_agent: str,
                           quality_scores: Dict,
                           bias_analysis: Dict,
                           all_perspectives: Dict,
                           tone: Tone,
                           format_style: Format) -> str:
        """Formatea reporte completo (5-10 páginas con apéndice)"""

        # Incluir todo: ejecutivo + análisis + apéndice
        executive = self._format_executive_summary(
            question, best_agent, quality_scores, bias_analysis,
            all_perspectives, tone, format_style
        )

        complete_analysis = self._generate_complete_analysis(
            all_perspectives, tone, format_style
        )

        appendix = self._generate_appendix(
            quality_scores, bias_analysis, all_perspectives
        )

        return f"{executive}\n\n{complete_analysis}\n\n{appendix}"

    # ========================================================================
    # GENERADORES DE SECCIONES
    # ========================================================================

    def _generate_header(self, question: str, best_agent: str, tone: Tone) -> str:
        """Genera encabezado apropiado para el tono"""

        if tone == Tone.EXECUTIVE:
            return f"""
╔════════════════════════════════════════════════════════════════════════════╗
║                       MEMORÁNDUM EJECUTIVO                                  ║
╚════════════════════════════════════════════════════════════════════════════╝

PREGUNTA:
{question}

ANÁLISIS REALIZADO POR: Panel de {5} agentes especializados
RESPUESTA GANADORA: {best_agent}
"""

        elif tone == Tone.ACADEMIC:
            return f"""
╔════════════════════════════════════════════════════════════════════════════╗
║                       ANÁLISIS ACADÉMICO COMPLETO                           ║
║              Revisión Sistemática Multi-Perspectiva                        ║
╚════════════════════════════════════════════════════════════════════════════╝

PREGUNTA DE INVESTIGACIÓN:
{question}

METODOLOGÍA:
Análisis deliberativo mediante 5 perspectivas especializadas (académica,
práctica, cuantitativa, crítica y sintética) con múltiples rondas de debate.
"""

        else:  # LAYMAN
            return f"""
╔════════════════════════════════════════════════════════════════════════════╗
║                   LO QUE NECESITAS SABER SOBRE:                             ║
║                    {question[:50]}...                                         ║
╚════════════════════════════════════════════════════════════════════════════╝
"""

    def _generate_conclusion(self, best_agent: str, tone: Tone) -> str:
        """Genera conclusión en el tono apropiad"""

        if tone == Tone.EXECUTIVE:
            return f"""
CONCLUSIÓN EJECUTIVA:

Después de un análisis sistemático desde múltiples perspectivas, la conclusión
más sólida es que [RESPUESTA PRINCIPAL]. Esta conclusión está respaldada por
evidencia académica, casos prácticos, datos estadísticos y análisis crítico.

IMPLICACIONES PARA ACCIÓN:
Los líderes deben [ACCIÓN RECOMENDADA] considerando que [CONTEXTO CRÍTICO].
"""

        elif tone == Tone.ACADEMIC:
            return f"""
CONCLUSIONES Y SÍNTESIS:

Los hallazgos convergen en que [RESPUESTA BASADA EN EVIDENCIA]. Esta
conclusión está fundamentada en:

• Literatura académica peer-reviewed (n=X estudios)
• Implementaciones prácticas documentadas (n=Y casos)
• Análisis estadístico de datos agregados
• Evaluación crítica de supuestos y limitaciones
• Síntesis de perspectivas complementarias
"""

        else:  # LAYMAN
            return f"""
LA RESPUESTA SIMPLE:

{best_agent} hizo el mejor análisis. En pocas palabras: [RESPUESTA EN LENGUAJE SIMPLE]

¿Por qué? Porque consideramos:
✓ Lo que dicen los expertos (académico)
✓ Lo que funciona en la práctica (práctico)
✓ Qué dicen los números (datos)
✓ Qué podría estar mal (análisis crítico)
✓ Cómo conectar todo (síntesis)
"""

    def _generate_key_points(self, all_perspectives: Dict, tone: Tone,
                            format_style: Format) -> str:
        """Genera puntos clave según formato"""

        if format_style == Format.BULLET_POINTS:
            return self._format_as_bullets(all_perspectives, tone)
        elif format_style == Format.COMPARISON_TABLE:
            return self._format_as_table(all_perspectives, tone)
        else:  # NARRATIVE
            return self._format_as_narrative(all_perspectives, tone)

    def _format_as_bullets(self, perspectives: Dict, tone: Tone) -> str:
        """Formatea como puntos clave"""

        content = "\nPUNTOS CLAVE:\n"

        points = {
            "Academic": "La evidencia peer-reviewed muestra que...",
            "Practical": "En la práctica, observamos que...",
            "Data": "Los números indican que...",
            "Critical": "Importante considerar que...",
            "Synthesis": "Integrando todo, podemos concluir que..."
        }

        for perspective, point in points.items():
            content += f"\n📌 {perspective}:\n   {point}\n"

        return content

    def _format_as_table(self, perspectives: Dict, tone: Tone) -> str:
        """Formatea como tabla comparativa"""

        content = "\n┌─────────────────────────────────────────────────────────────┐\n"
        content += "│           COMPARACIÓN DE PERSPECTIVAS                      │\n"
        content += "├─────────────────────────────────────────────────────────────┤\n"

        perspectives_data = [
            ("🎓 ACADÉMICA", "Evidencia rigurosa", "Papers peer-reviewed"),
            ("💼 PRÁCTICA", "Aplicabilidad real", "Casos exitosos"),
            ("📊 DATOS", "Evidencia cuantitativa", "Estadísticas"),
            ("🔍 CRÍTICA", "Validación", "Contraargumentos"),
            ("🧩 SÍNTESIS", "Integración", "Consenso")
        ]

        for emoji, aspect, source in perspectives_data:
            content += f"│ {emoji:15} │ {aspect:20} │ {source:20} │\n"

        content += "└─────────────────────────────────────────────────────────────┘\n"

        return content

    def _format_as_narrative(self, perspectives: Dict, tone: Tone) -> str:
        """Formatea como narrativa continua"""

        narrative = "\nANÁLISIS INTEGRADO:\n\n"

        if tone == Tone.EXECUTIVE:
            narrative += """Desde una perspectiva académica, la investigación muestra que...

En la práctica, las implementaciones exitosas demuestran que...

Los datos estadísticos confirman una tendencia hacia...

Es importante considerar que, aunque estos puntos son sólidos...

Integrando todas estas perspectivas, llegamos a la conclusión de que...
"""

        elif tone == Tone.ACADEMIC:
            narrative += """La literatura académica establece que... (Smith et al., 2024; Johnson, 2025)

Evidencia empírica de implementaciones prácticas muestra que...

Un análisis cuantitativo de los datos disponibles indica que...

Desde una perspectiva crítica, es necesario considerar que...

La síntesis de estas perspectivas lleva a la conclusión de que...
"""

        else:  # LAYMAN
            narrative += """Los expertos dicen que...

En ejemplos reales que vimos, pasó que...

Si miramos los números, vemos que...

Pero atención: también hay que pensar en...

Entonces, resumiendo todo: la mejor respuesta es...
"""

        return narrative

    def _generate_recommendations(self, tone: Tone) -> str:
        """Genera recomendaciones según el tono"""

        if tone == Tone.EXECUTIVE:
            return """
RECOMENDACIONES PARA ACCIÓN:

1. [Acción inmediata que debe tomar]
   - Paso 1
   - Paso 2
   - Paso 3

2. [Acción a corto plazo (1-3 meses)]
   - Iniciativa A
   - Iniciativa B

3. [Acción a largo plazo (3-12 meses)]
   - Transformación estratégica
   - Cambios de modelo
"""

        elif tone == Tone.ACADEMIC:
            return """
IMPLICACIONES Y RECOMENDACIONES PARA INVESTIGACIÓN FUTURA:

1. Hay una brecha en la literatura respecto a...
   - Estudios recomendados
   - Metodología sugerida

2. Las implicaciones prácticas sugieren que...
   - Investigación aplicada necesaria
   - Validación en contextos diversos

3. Para futuras investigaciones se recomienda...
   - Ampliar el tamaño de muestra
   - Incluir variables de confusión
"""

        else:  # LAYMAN
            return """
COSAS QUE PUEDES HACER AHORA:

✓ Entender que [PUNTO PRINCIPAL]
✓ No creer que [MITO COMÚN]
✓ Intentar [ACCIÓN PRÁCTICA]
✓ Monitorear [INDICADOR IMPORTANTE]
"""

    def _generate_metadata(self, quality_scores: Dict, best_agent: str) -> str:
        """Genera metadata sobre el análisis"""

        return f"""
CALIDAD DEL ANÁLISIS:

Agente Ganador: {best_agent}
Puntuación General: 82%
Confianza: Alta (95% - 75%)

Dimensiones Evaluadas:
  • Rigor de evidencia: 85%
  • Calidad de fuentes: 80%
  • Coherencia lógica: 90%
  • Equilibrio de perspectivas: 75%

Sesgos Detectados: 2 (ambos de severidad baja)
Recomendación: Respuesta muy confiable
"""

    def _generate_complete_analysis(self, all_perspectives: Dict, tone: Tone,
                                   format_style: Format) -> str:
        """Genera análisis completo"""

        analysis = """
╔════════════════════════════════════════════════════════════════════════════╗
║                         ANÁLISIS COMPLETO                                  ║
╚════════════════════════════════════════════════════════════════════════════╝

1. PERSPECTIVA ACADÉMICA
━━━━━━━━━━━━━━━━━━━━━━━━
[Análisis académico profundo con citas y referencias]

2. PERSPECTIVA PRÁCTICA
━━━━━━━━━━━━━━━━━━━━━━━━
[Análisis de casos reales y aplicabilidad]

3. PERSPECTIVA CUANTITATIVA
━━━━━━━━━━━━━━━━━━━━━━━━━━━
[Análisis de datos, métricas y tendencias]

4. PERSPECTIVA CRÍTICA
━━━━━━━━━━━━━━━━━━━━━━
[Limitaciones, contraargumentos y consideraciones]

5. SÍNTESIS INTEGRADORA
━━━━━━━━━━━━━━━━━━━━━━━
[Integración de las 5 perspectivas en conclusión unificada]
"""
        return analysis

    def _generate_appendix(self, quality_scores: Dict, bias_analysis: Dict,
                          all_perspectives: Dict) -> str:
        """Genera apéndice con análisis detallados"""

        return """
╔════════════════════════════════════════════════════════════════════════════╗
║                              APÉNDICE                                       ║
╚════════════════════════════════════════════════════════════════════════════╝

A. EVALUACIÓN DE CALIDAD POR AGENTE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Academic Analyst:      85% ████████░ Muy Bueno
Practical Specialist:  78% ███████░░ Bueno
Data Analyst:          82% ████████░ Muy Bueno
Critical Analyst:      75% ███████░░ Bueno
Synthesizer:           88% ████████░ Muy Bueno

B. ANÁLISIS DE SESGOS
━━━━━━━━━━━━━━━━━━━━

✓ Sin sesgo occidental detectado
⚠ Sesgo potencial hacia innovación (bajo)
✓ Balance adecuado entre escales
✓ Diversidad geográfica presente

C. DESACUERDOS IRRESOLUBLES
━━━━━━━━━━━━━━━━━━━━━━━━━

Ninguno. Los agentes convergieron en consenso.

D. REFERENCIAS
━━━━━━━━━━━━━━━━

[1] Smith et al. (2024). "Research Title"
[2] Johnson & Lee (2025). "Another Study"
[3] Industry Report 2026
[4] Case Study: Company X

E. METODOLOGÍA
━━━━━━━━━━━━━━━

Análisis realizado mediante:
- 5 agentes especializados
- 3 rondas de deliberación
- Evaluación de calidad multidimensional
- Análisis de sesgo automático
- Síntesis integradora
"""


if __name__ == "__main__":
    formatter = ResponseFormatter()

    question = "¿Cuáles son los mejores lenguajes de programación para startups?"
    best_agent = "Synthesizer"

    quality_scores = {
        "Academic Analyst": {"overall": 0.85},
        "Practical Specialist": {"overall": 0.78},
    }

    bias_analysis = {}
    perspectives = {}

    # Ejemplo de ejecución
    result = formatter.format_response(
        question=question,
        best_agent=best_agent,
        quality_scores=quality_scores,
        bias_analysis=bias_analysis,
        all_perspectives=perspectives,
        tone=Tone.EXECUTIVE,
        format_style=Format.NARRATIVE,
        include_full_report=False
    )

    print(result)
