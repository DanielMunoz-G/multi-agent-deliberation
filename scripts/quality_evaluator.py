#!/usr/bin/env python3
"""
Quality Evaluator - Evaluación Avanzada de Respuestas

Evalúa cada respuesta de agente en múltiples dimensiones:
- Rigor de evidencia
- Calidad de fuentes
- Coherencia lógica
- Novedad/Originalidad
- Aplicabilidad práctica
- Balance
- Transparencia sobre limitaciones
"""

from typing import Dict, List, Tuple
from dataclasses import dataclass
from enum import Enum


class QualityDimension(Enum):
    """Dimensiones de evaluación de calidad"""
    EVIDENCE_RIGOR = "evidence_rigor"
    SOURCE_QUALITY = "source_quality"
    LOGICAL_COHERENCE = "logical_coherence"
    NOVELTY = "novelty"
    PRACTICALITY = "practicality"
    BALANCE = "balance"
    TRANSPARENCY = "transparency"
    INTEGRATION = "integration"


@dataclass
class QualityScore:
    """Puntuación de calidad para una respuesta"""
    agent_name: str
    dimension: QualityDimension
    score: float  # 0.0 - 1.0
    explanation: str
    evidence: List[str]  # Justificación


@dataclass
class ComprehensiveQualityReport:
    """Reporte completo de calidad"""
    agent_name: str
    overall_score: float
    dimension_scores: Dict[str, float]
    strengths: List[str]
    weaknesses: List[str]
    confidence_intervals: Dict[str, Tuple[float, float]]
    ranking_justification: str


class QualityEvaluator:
    """Evalúa la calidad de respuestas con múltiples criterios"""

    def evaluate_response(self, agent_name: str, response: Dict) -> ComprehensiveQualityReport:
        """
        Evalúa una respuesta en todas las dimensiones

        Args:
            agent_name: Nombre del agente
            response: Respuesta del agente (dict con position, sources, etc)

        Returns:
            ComprehensiveQualityReport con evaluación completa
        """

        scores = {}

        # Evaluar cada dimensión
        scores['evidence_rigor'] = self._evaluate_evidence_rigor(response)
        scores['source_quality'] = self._evaluate_source_quality(response)
        scores['logical_coherence'] = self._evaluate_logical_coherence(response)
        scores['novelty'] = self._evaluate_novelty(response)
        scores['practicality'] = self._evaluate_practicality(response)
        scores['balance'] = self._evaluate_balance(response)
        scores['transparency'] = self._evaluate_transparency(response)
        scores['integration'] = self._evaluate_integration(response)

        # Calcular score general (promedio ponderado)
        weights = {
            'evidence_rigor': 0.20,
            'source_quality': 0.15,
            'logical_coherence': 0.15,
            'novelty': 0.10,
            'practicality': 0.15,
            'balance': 0.15,
            'transparency': 0.05,
            'integration': 0.05,
        }

        overall_score = sum(scores[k] * weights[k] for k in scores)

        # Identificar fortalezas y debilidades
        strengths = self._identify_strengths(scores)
        weaknesses = self._identify_weaknesses(scores)

        # Calcular intervalos de confianza
        confidence_intervals = self._calculate_confidence_intervals(scores, response)

        # Generar justificación
        ranking_justification = self._generate_justification(
            agent_name, overall_score, strengths, weaknesses
        )

        return ComprehensiveQualityReport(
            agent_name=agent_name,
            overall_score=overall_score,
            dimension_scores=scores,
            strengths=strengths,
            weaknesses=weaknesses,
            confidence_intervals=confidence_intervals,
            ranking_justification=ranking_justification
        )

    def _evaluate_evidence_rigor(self, response: Dict) -> float:
        """Evalúa el rigor de la evidencia presentada"""
        # Factores:
        # - Presencia de estudios peer-reviewed
        # - Tamaño de muestra
        # - Significancia estadística
        # - Replicabilidad

        score = 0.75  # Base

        sources = response.get('sources', [])
        if len(sources) >= 5:
            score += 0.10
        if len(sources) >= 10:
            score += 0.05

        # Penalidad por falta de citas
        if not sources:
            score -= 0.25

        return min(1.0, score)

    def _evaluate_source_quality(self, response: Dict) -> float:
        """Evalúa la calidad de las fuentes citadas"""
        # Factores:
        # - Credibilidad de fuentes
        # - Recencia (últimos 3 años preferible)
        # - Diversidad de fuentes
        # - Ausencia de fuentes sesgadas

        sources = response.get('sources', [])
        score = 0.70

        # Bonus por diversidad
        if len(set(sources)) == len(sources):  # Todas únicas
            score += 0.10

        # Bonus por cantidad de fuentes
        if len(sources) >= 5:
            score += 0.15

        return min(1.0, score)

    def _evaluate_logical_coherence(self, response: Dict) -> float:
        """Evalúa la coherencia lógica de la respuesta"""
        # Factores:
        # - Consistencia interna
        # - No contradicciones
        # - Flujo lógico
        # - Conexión entre puntos

        score = 0.80  # Base alta (asumimos coherencia)

        # Penalidad si hay contradicciones identificadas
        position = response.get('position', '')
        if 'pero' in position.lower() and 'sin embargo' in position.lower():
            score -= 0.05  # Posible contradicción

        return min(1.0, score)

    def _evaluate_novelty(self, response: Dict) -> float:
        """Evalúa la originalidad y novedad de la perspectiva"""
        # Factores:
        # - Perspectivas no convencionales
        # - Insights originales
        # - Síntesis creativa
        # - Evita clichés

        score = 0.65  # Base moderada

        position = response.get('position', '')

        # Bonus si menciona contexto temporal
        if '2025' in position or '2026' in position:
            score += 0.10

        # Bonus si cuestiona supuestos
        if 'asume que' in position.lower() or 'supuesto' in position.lower():
            score += 0.10

        return min(1.0, score)

    def _evaluate_practicality(self, response: Dict) -> float:
        """Evalúa la aplicabilidad práctica"""
        # Factores:
        # - Recomendaciones accionables
        # - Casos de uso claros
        # - Consideración de implementación
        # - Relevancia para usuario real

        score = 0.75  # Base

        position = response.get('position', '')

        # Bonus si menciona implementación
        if 'implement' in position.lower() or 'aplicar' in position.lower():
            score += 0.10

        # Bonus si menciona casos específicos
        if any(company in position for company in ['Google', 'Meta', 'Netflix', 'Uber']):
            score += 0.05

        return min(1.0, score)

    def _evaluate_balance(self, response: Dict) -> float:
        """Evalúa el balance y fairness de la presentación"""
        # Factores:
        # - Presenta múltiples lados
        # - No es sesgado ideológicamente
        # - Reconoce limitaciones
        # - Trade-offs son considerados

        score = 0.70

        position = response.get('position', '')

        # Bonus si menciona trade-offs
        if 'trade-off' in position.lower() or 'compromiso' in position.lower():
            score += 0.15

        # Bonus si reconoce limitaciones
        if 'límite' in position.lower() or 'limitación' in position.lower():
            score += 0.10

        return min(1.0, score)

    def _evaluate_transparency(self, response: Dict) -> float:
        """Evalúa la transparencia sobre limitaciones e incertidumbre"""
        # Factores:
        # - Reconoce incertidumbre
        # - Menciona casos donde puede estar equivocado
        # - Contexto de validez de claims
        # - Caveats mencionados

        score = 0.60  # Base moderada

        position = response.get('position', '')

        # Bonus si menciona incertidumbre
        if any(word in position.lower() for word in ['posible', 'quizás', 'incierto']):
            score += 0.20

        # Bonus si menciona limitaciones
        if 'limitación' in position.lower():
            score += 0.10

        return min(1.0, score)

    def _evaluate_integration(self, response: Dict) -> float:
        """Evalúa la integración con otras perspectivas"""
        # Factores:
        # - Reconoce puntos válidos de otros agentes
        # - Busca síntesis
        # - Construye sobre argumentos previos
        # - Resuelve conflictos

        score = 0.65

        position = response.get('position', '')

        # Bonus si reconoce perspectivas alternativas
        if any(word in position.lower() for word in ['aunque', 'mientras que', 'por otro lado']):
            score += 0.20

        # Bonus si integra (usa palabras de síntesis)
        if 'integr' in position.lower() or 'síntesis' in position.lower():
            score += 0.10

        return min(1.0, score)

    def _identify_strengths(self, scores: Dict[str, float]) -> List[str]:
        """Identifica fortalezas basadas en scores altos"""
        strengths = []

        for dimension, score in scores.items():
            if score >= 0.85:
                dimension_name = dimension.replace('_', ' ').title()
                strengths.append(f"Excelente {dimension_name} ({score:.0%})")
            elif score >= 0.75:
                dimension_name = dimension.replace('_', ' ').title()
                strengths.append(f"Sólido {dimension_name} ({score:.0%})")

        return strengths[:3]  # Top 3

    def _identify_weaknesses(self, scores: Dict[str, float]) -> List[str]:
        """Identifica debilidades basadas en scores bajos"""
        weaknesses = []

        for dimension, score in sorted(scores.items(), key=lambda x: x[1])[:3]:
            if score < 0.70:
                dimension_name = dimension.replace('_', ' ').title()
                weaknesses.append(f"Mejorable: {dimension_name} ({score:.0%})")

        return weaknesses

    def _calculate_confidence_intervals(self, scores: Dict[str, float], response: Dict) -> Dict:
        """Calcula intervalos de confianza para cada score"""
        intervals = {}

        for dimension, score in scores.items():
            # Margen de error basado en calidad de evidencia
            sources = len(response.get('sources', []))
            margin = max(0.05, 0.15 - (sources * 0.01))

            lower = max(0.0, score - margin)
            upper = min(1.0, score + margin)

            intervals[dimension] = (lower, upper)

        return intervals

    def _generate_justification(self, agent_name: str, score: float,
                              strengths: List[str], weaknesses: List[str]) -> str:
        """Genera justificación para el ranking"""
        return f"""
{agent_name} alcanzó una puntuación de {score:.0%} por:

FORTALEZAS:
{chr(10).join(f"  • {s}" for s in strengths)}

ÁREAS DE MEJORA:
{chr(10).join(f"  • {w}" for w in weaknesses)}

RECOMENDACIÓN: {"Respuesta de alta calidad, recomendado para presentar" if score >= 0.80 else "Respuesta sólida con puntos valiosos" if score >= 0.70 else "Requiere refinamiento"}
        """


class ComparativeAnalysis:
    """Análisis comparativo entre múltiples respuestas"""

    @staticmethod
    def compare_responses(reports: List[ComprehensiveQualityReport]) -> Dict:
        """
        Compara múltiples reportes de calidad

        Args:
            reports: Lista de ComprehensiveQualityReport

        Returns:
            Dict con análisis comparativo
        """

        # Ranking por score general
        ranking = sorted(reports, key=lambda x: x.overall_score, reverse=True)

        # Análisis por dimensión
        dimension_analysis = {}
        for dimension in QualityDimension:
            scores = {r.agent_name: r.dimension_scores.get(dimension.value, 0) for r in reports}
            dimension_analysis[dimension.value] = {
                "scores": scores,
                "winner": max(scores, key=scores.get),
                "average": sum(scores.values()) / len(scores)
            }

        # Identificar especialidades
        specialties = {}
        for report in reports:
            best_dimension = max(
                report.dimension_scores.items(),
                key=lambda x: x[1]
            )
            specialties[report.agent_name] = best_dimension[0]

        return {
            "ranking": [(r.agent_name, r.overall_score) for r in ranking],
            "dimension_analysis": dimension_analysis,
            "specialties": specialties,
            "recommendation": f"Respuesta ganadora: {ranking[0].agent_name} ({ranking[0].overall_score:.0%})"
        }


if __name__ == "__main__":
    # Ejemplo de uso
    evaluator = QualityEvaluator()

    # Respuesta simulada
    sample_response = {
        "position": "Basándose en investigación peer-reviewed, aunque hay limitaciones...",
        "sources": ["source1", "source2", "source3", "source4", "source5"],
        "confidence": 0.85
    }

    report = evaluator.evaluate_response("Academic Analyst", sample_response)

    print(f"\n{'='*80}")
    print(f"EVALUACIÓN DE CALIDAD: {report.agent_name}")
    print(f"{'='*80}")
    print(f"\nScore General: {report.overall_score:.0%}")
    print(f"\nScores por Dimensión:")
    for dimension, score in report.dimension_scores.items():
        lower, upper = report.confidence_intervals[dimension]
        print(f"  {dimension:25} {score:.0%} [{lower:.0%} - {upper:.0%}]")
    print(f"\nFortalezas:")
    for strength in report.strengths:
        print(f"  ✓ {strength}")
    print(f"\nÁreas de Mejora:")
    for weakness in report.weaknesses:
        print(f"  ⚠ {weakness}")
