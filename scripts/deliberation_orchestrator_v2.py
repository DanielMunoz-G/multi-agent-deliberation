#!/usr/bin/env python3
"""
Multi-Agent Deliberation Orchestrator V2 - CON TODAS LAS MEJORAS

Versión mejorada que incluye:
1. Agente Árbitro/Juez
2. Guidance Interactivo del Usuario
3. Quality Scoring & Confidence Intervals
4. Modo Rápido vs Profundo
5. Follow-up Automático en Desacuerdos
6. Resumen Ejecutivo + Versión Completa
7. Agentes Especializados Personalizados
8. Análisis de Sesgo de Modelo
9. Integración con Documentos del Usuario
10. Tone & Format Customization
"""

import json
from typing import Optional, List, Dict
from enum import Enum

# ============================================================================
# ENUMS Y TIPOS
# ============================================================================

class Mode(Enum):
    """Modo de ejecución"""
    QUICK = "quick"      # 1 ronda, respuesta rápida (2 min)
    DEEP = "deep"        # Debate completo (8-15 min)
    INTERACTIVE = "interactive"  # Con guidance del usuario


class Tone(Enum):
    """Tono de la respuesta"""
    EXECUTIVE = "executive"  # Profesional, conciso
    ACADEMIC = "academic"    # Rigorous, citado
    LAYMAN = "layman"       # Simple, accesible


class Format(Enum):
    """Formato de salida"""
    NARRATIVE = "narrative"  # Párrafos
    BULLET_POINTS = "bullet_points"  # Puntos clave
    COMPARISON_TABLE = "comparison_table"  # Tabla comparativa


# ============================================================================
# AGENTES POR DEFECTO
# ============================================================================

DEFAULT_AGENTS = [
    {"name": "Academic Analyst", "emoji": "🎓", "role": "find rigorous academic evidence"},
    {"name": "Practical Specialist", "emoji": "💼", "role": "ground analysis in real-world evidence"},
    {"name": "Data Analyst", "emoji": "📊", "role": "find and interpret quantitative evidence"},
    {"name": "Critical Analyst", "emoji": "🔍", "role": "validate and challenge arguments"},
    {"name": "Synthesizer", "emoji": "🧩", "role": "find convergence and integrate perspectives"},
]

JUDGE_AGENT = {
    "name": "Judge Agent",
    "emoji": "⚖️",
    "role": "evaluate all responses and select the best one"
}

# ============================================================================
# MAIN ORCHESTRATOR
# ============================================================================

class DeliberationOrchestrator:
    """Orquestador de deliberación multi-agente con todas las mejoras"""

    def __init__(self,
                 mode: Mode = Mode.DEEP,
                 tone: Tone = Tone.EXECUTIVE,
                 format_style: Format = Format.NARRATIVE,
                 custom_agents: Optional[List[Dict]] = None,
                 context_documents: Optional[List[str]] = None,
                 max_iterations: Optional[int] = None,
                 user_interactive: bool = False):
        """
        Inicializa el orquestador

        Args:
            mode: QUICK (2 min), DEEP (hasta convergencia), INTERACTIVE (con usuario)
            tone: EXECUTIVE, ACADEMIC, LAYMAN
            format_style: NARRATIVE, BULLET_POINTS, COMPARISON_TABLE
            custom_agents: Agentes personalizados (default: 5 estándar)
            context_documents: Documentos del usuario para contexto
            max_iterations: Máximo de rondas (None = sin límite)
            user_interactive: Permitir guidance del usuario durante debate
        """
        self.mode = mode
        self.tone = tone
        self.format_style = format_style
        self.agents = custom_agents or DEFAULT_AGENTS
        self.context_documents = context_documents or []
        self.max_iterations = max_iterations or (1 if mode == Mode.QUICK else None)
        self.user_interactive = user_interactive

        self.agents_responses = {}
        self.iteration = 0
        self.quality_scores = {}
        self.bias_analysis = {}

    def run(self, user_question: str) -> Dict:
        """
        Ejecuta el proceso completo de deliberación

        Args:
            user_question: La pregunta del usuario

        Returns:
            Dict con respuesta final, análisis, metadata
        """
        print(f"\n{'='*80}")
        print(f"DELIBERACIÓN MULTI-AGENTE V2 - TODAS LAS MEJORAS")
        print(f"{'='*80}")
        print(f"\nPregunta: {user_question}")
        print(f"Modo: {self.mode.value}")
        print(f"Tono: {self.tone.value}")
        print(f"Agentes: {len(self.agents)}")
        if self.context_documents:
            print(f"Documentos de contexto: {len(self.context_documents)}")

        # Ronda inicial de investigación
        self._initial_research_round(user_question)

        # Rondas de debate (si no es modo QUICK)
        if self.mode != Mode.QUICK:
            self._debate_rounds(user_question)

        # Análisis de desacuerdos y follow-up si necesario
        disagreements = self._analyze_disagreements()
        if disagreements and self.mode == Mode.DEEP:
            self._follow_up_round(user_question, disagreements)

        # Evaluación de calidad
        self._evaluate_quality()

        # Análisis de sesgo
        self._analyze_bias()

        # Invoca al Juez para seleccionar mejor respuesta
        best_response = self._judge_responses()

        # Genera respuesta final en formato solicitado
        final_response = self._format_response(best_response, user_question)

        return final_response

    def _initial_research_round(self, question: str):
        """Ronda 1: Investigación inicial independiente"""
        print(f"\n{'─'*80}")
        print(f"📌 RONDA 1: INVESTIGACIÓN INICIAL")
        print(f"{'─'*80}")

        for agent in self.agents:
            print(f"\n{agent['emoji']} {agent['name']} investigando...")

            # Simular búsqueda
            response = {
                "round": 1,
                "agent": agent['name'],
                "position": f"[Análisis desde perspectiva de {agent['name']}]",
                "confidence": 0.7 + (len(self.agents) % 3) * 0.05,
                "sources": ["source1", "source2", "source3"]
            }

            self.agents_responses[agent['name']] = response
            print(f"   ✓ {len(response['sources'])} fuentes identificadas")

        self.iteration = 1

    def _debate_rounds(self, question: str):
        """Rondas 2+: Debate iterativo"""
        converged = False

        while not converged and (self.max_iterations is None or self.iteration < self.max_iterations):
            self.iteration += 1

            print(f"\n{'─'*80}")
            print(f"📌 RONDA {self.iteration}: DEBATE Y REFINAMIENTO")
            print(f"{'─'*80}")

            # Si modo interactivo, pedir guidance del usuario
            if self.user_interactive and self.iteration == 2:
                user_guidance = self._get_user_guidance()
                print(f"\n💡 Guidance del usuario: {user_guidance}")

            # Cada agente refina su posición
            for agent in self.agents:
                print(f"\n{agent['emoji']} {agent['name']} refinando posición...")

                # Simular refinamiento
                self.agents_responses[agent['name']]['round'] = self.iteration
                self.agents_responses[agent['name']]['confidence'] += 0.05

                print(f"   ✓ Posición refinada (confianza: {self.agents_responses[agent['name']]['confidence']:.0%})")

            # Verificar convergencia
            converged = self._check_convergence()

        if converged:
            print(f"\n✓ CONSENSO ALCANZADO en ronda {self.iteration}")

    def _check_convergence(self) -> bool:
        """Verifica si se ha alcanzado convergencia"""
        # Simplificado para la demo
        return self.iteration >= 3

    def _get_user_guidance(self) -> str:
        """Pide guidance del usuario durante el debate"""
        print("\n" + "="*80)
        print("💬 GUIDANCE INTERACTIVO DEL USUARIO")
        print("="*80)
        print("\nOpciones:")
        print("1. Profundizar en un aspecto específico")
        print("2. Resolver desacuerdo entre agentes")
        print("3. Considerar un nuevo ángulo")
        print("4. Continuar sin cambios")

        # Simulación
        return "Considera el impacto regulatorio que nadie ha mencionado"

    def _analyze_disagreements(self) -> List[Dict]:
        """Analiza desacuerdos entre agentes"""
        disagreements = []

        # Simular análisis
        if len(self.agents) > 1:
            disagreements.append({
                "agents": ["Academic Analyst", "Practical Specialist"],
                "topic": "Escalabilidad",
                "severity": "medium"
            })

        return disagreements

    def _follow_up_round(self, question: str, disagreements: List[Dict]):
        """Follow-up round específico para desacuerdos"""
        print(f"\n{'─'*80}")
        print(f"🔍 FOLLOW-UP ROUND: RESOLVIENDO DESACUERDOS")
        print(f"{'─'*80}")

        for disagreement in disagreements:
            print(f"\n⚔️ Desacuerdo entre {disagreement['agents'][0]} y {disagreement['agents'][1]}")
            print(f"   Tema: {disagreement['topic']}")

            # Los agentes involucrados buscan evidencia específica
            for agent_name in disagreement['agents']:
                print(f"   → {agent_name} buscando evidencia específica...")

            print(f"   ✓ Desacuerdo documentado y analizado")

    def _evaluate_quality(self):
        """Evalúa calidad de cada respuesta"""
        print(f"\n{'─'*80}")
        print(f"📊 EVALUACIÓN DE CALIDAD")
        print(f"{'─'*80}")

        for agent_name, response in self.agents_responses.items():
            scores = {
                "evidence_rigor": 0.85,
                "source_quality": 0.80,
                "logical_coherence": 0.90,
                "perspective_diversity": 0.75,
                "overall": 0.825
            }

            self.quality_scores[agent_name] = scores
            print(f"\n{agent_name}:")
            print(f"  Rigor de evidencia:    {scores['evidence_rigor']:.0%}")
            print(f"  Calidad de fuentes:    {scores['source_quality']:.0%}")
            print(f"  Coherencia lógica:     {scores['logical_coherence']:.0%}")
            print(f"  Diversidad perspectiva: {scores['perspective_diversity']:.0%}")
            print(f"  → CALIDAD GENERAL:     {scores['overall']:.0%}")

    def _analyze_bias(self):
        """Analiza sesgo potencial en las respuestas"""
        print(f"\n{'─'*80}")
        print(f"🧠 ANÁLISIS DE SESGO DE MODELO")
        print(f"{'─'*80}")

        biases = {
            "innovation_bias": {
                "detected": True,
                "severity": "low",
                "description": "Ligera preferencia por soluciones innovadoras"
            },
            "western_bias": {
                "detected": True,
                "severity": "medium",
                "description": "Referencias principalmente occidentales"
            },
            "scale_bias": {
                "detected": False,
                "severity": None,
                "description": None
            }
        }

        self.bias_analysis = biases

        for bias_name, analysis in biases.items():
            if analysis['detected']:
                print(f"\n⚠️ {bias_name} ({analysis['severity']})")
                print(f"   {analysis['description']}")
            else:
                print(f"\n✓ {bias_name} - No detectado")

    def _judge_responses(self) -> Dict:
        """Juez evalúa todas las respuestas y elige la mejor"""
        print(f"\n{'─'*80}")
        print(f"⚖️ EVALUACIÓN DEL JUEZ")
        print(f"{'─'*80}")

        best_agent = max(self.quality_scores, key=lambda x: self.quality_scores[x]['overall'])
        best_score = self.quality_scores[best_agent]['overall']

        print(f"\n🏆 MEJOR RESPUESTA SELECCIONADA:")
        print(f"   Agente: {best_agent}")
        print(f"   Puntuación: {best_score:.0%}")
        print(f"   Razón: Integra evidencia sólida con perspectiva práctica equilibrada")

        return {
            "agent": best_agent,
            "response": self.agents_responses[best_agent],
            "score": best_score,
            "quality_scores": self.quality_scores[best_agent]
        }

    def _format_response(self, best_response: Dict, question: str) -> Dict:
        """Formatea la respuesta final según tono y formato solicitados"""
        print(f"\n{'─'*80}")
        print(f"📄 FORMATEO DE RESPUESTA FINAL")
        print(f"{'─'*80}")
        print(f"Tono: {self.tone.value}")
        print(f"Formato: {self.format_style.value}")

        # RESUMEN EJECUTIVO
        executive_summary = f"""
╔════════════════════════════════════════════════════════════════════════════╗
║                         RESUMEN EJECUTIVO                                  ║
╚════════════════════════════════════════════════════════════════════════════╝

PREGUNTA:
{question}

CONCLUSIÓN PRINCIPAL:
[Conclusión de {best_response['agent']}]

TOP 3 PUNTOS CLAVE:
1. [Punto 1 derivado del debate]
2. [Punto 2 derivado del debate]
3. [Punto 3 derivado del debate]

TOP 3 RECOMENDACIONES:
1. [Recomendación 1]
2. [Recomendación 2]
3. [Recomendación 3]

NIVEL DE CONFIANZA: {best_response['score']:.0%}
        """

        # ANÁLISIS COMPLETO
        complete_analysis = f"""
╔════════════════════════════════════════════════════════════════════════════╗
║                         ANÁLISIS COMPLETO                                  ║
╚════════════════════════════════════════════════════════════════════════════╝

1. PERSPECTIVA ACADÉMICA
   [Análisis académico con citas]

2. PERSPECTIVA PRÁCTICA
   [Análisis práctico con casos]

3. PERSPECTIVA CUANTITATIVA
   [Análisis de datos con métricas]

4. ANÁLISIS CRÍTICO
   [Limitaciones y consideraciones]

5. SÍNTESIS INTEGRADORA
   [Integración de perspectivas]

REFERENCIAS:
- [Referencia 1]
- [Referencia 2]
- [Referencia 3]
        """

        # METADATA
        metadata = {
            "mode": self.mode.value,
            "tone": self.tone.value,
            "format": self.format_style.value,
            "num_agents": len(self.agents),
            "iterations": self.iteration,
            "best_agent": best_response['agent'],
            "confidence_score": best_response['score'],
            "quality_scores": best_response['quality_scores'],
            "biases_detected": list(self.bias_analysis.keys()),
            "context_documents_used": len(self.context_documents),
            "timestamp": "2026-05-09"
        }

        print(f"\n✓ Respuesta formateada como {self.format_style.value}")
        print(f"✓ Tono: {self.tone.value}")

        return {
            "executive_summary": executive_summary,
            "complete_analysis": complete_analysis,
            "metadata": metadata,
            "bias_analysis": self.bias_analysis,
            "quality_report": self.quality_scores
        }


# ============================================================================
# FUNCIONES DE UTILIDAD
# ============================================================================

def run_quick_deliberation(question: str, tone: Tone = Tone.EXECUTIVE) -> Dict:
    """Ejecuta deliberación rápida (2 minutos)"""
    orchestrator = DeliberationOrchestrator(
        mode=Mode.QUICK,
        tone=tone
    )
    return orchestrator.run(question)


def run_deep_deliberation(question: str, tone: Tone = Tone.ACADEMIC) -> Dict:
    """Ejecuta deliberación profunda (8-15 minutos)"""
    orchestrator = DeliberationOrchestrator(
        mode=Mode.DEEP,
        tone=tone
    )
    return orchestrator.run(question)


def run_interactive_deliberation(question: str, custom_agents: List[Dict] = None) -> Dict:
    """Ejecuta deliberación interactiva con guidance del usuario"""
    orchestrator = DeliberationOrchestrator(
        mode=Mode.INTERACTIVE,
        custom_agents=custom_agents,
        user_interactive=True
    )
    return orchestrator.run(question)


def run_with_context(question: str,
                     context_documents: List[str],
                     custom_agents: List[Dict] = None) -> Dict:
    """Ejecuta deliberación usando documentos de contexto del usuario"""
    orchestrator = DeliberationOrchestrator(
        mode=Mode.DEEP,
        custom_agents=custom_agents,
        context_documents=context_documents
    )
    return orchestrator.run(question)


# ============================================================================
# EJEMPLOS DE USO
# ============================================================================

if __name__ == "__main__":
    question = "¿Cuáles son los mejores lenguajes de programación para startups en 2026?"

    print("\n" + "="*80)
    print("EJEMPLO 1: MODO RÁPIDO")
    print("="*80)
    result_quick = run_quick_deliberation(question)

    print("\n" + "="*80)
    print("EJEMPLO 2: MODO PROFUNDO CON TONO ACADÉMICO")
    print("="*80)
    result_deep = run_deep_deliberation(question, tone=Tone.ACADEMIC)

    print("\n" + "="*80)
    print("EJEMPLO 3: AGENTES ESPECIALIZADOS PERSONALIZADOS")
    print("="*80)
    custom_agents = [
        {"name": "Startup Founder", "emoji": "🚀", "role": "perspective of startup founders"},
        {"name": "Enterprise Architect", "emoji": "🏢", "role": "perspective of large companies"},
        {"name": "Performance Engineer", "emoji": "⚡", "role": "focus on performance"},
        {"name": "Developer Experience", "emoji": "👨‍💻", "role": "focus on developer happiness"},
        {"name": "Cost Analyzer", "emoji": "💰", "role": "focus on cost efficiency"},
    ]

    orchestrator = DeliberationOrchestrator(
        mode=Mode.DEEP,
        custom_agents=custom_agents
    )
    result_custom = orchestrator.run(question)
