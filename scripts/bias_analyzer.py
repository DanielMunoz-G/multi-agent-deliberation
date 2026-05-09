#!/usr/bin/env python3
"""
Bias Analyzer - Análisis Automático de Sesgos

Detecta sesgos potenciales en las respuestas de los agentes:
- Sesgo de innovación (favorecer lo nuevo)
- Sesgo occidental (perspectiva occidental)
- Sesgo empresarial grande (favorecer grandes empresas)
- Sesgo de recencia (favorecer información reciente)
- Sesgo ideológico (preferencias políticas)
- Sesgo de disponibilidad (basarse en ejemplos accesibles)
- Sesgo de confirmación (buscar solo confirmación)
- Sesgo geográfico (concentración en ciertos países)
"""

from typing import Dict, List, Tuple
from dataclasses import dataclass
from enum import Enum


class BiasType(Enum):
    """Tipos de sesgo detectables"""
    INNOVATION_BIAS = "innovation_bias"
    WESTERN_BIAS = "western_bias"
    SCALE_BIAS = "scale_bias"
    RECENCY_BIAS = "recency_bias"
    IDEOLOGICAL_BIAS = "ideological_bias"
    AVAILABILITY_BIAS = "availability_bias"
    CONFIRMATION_BIAS = "confirmation_bias"
    GEOGRAPHIC_BIAS = "geographic_bias"


class SeverityLevel(Enum):
    """Nivel de severidad del sesgo"""
    NONE = "none"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass
class BiasDetection:
    """Detección de un sesgo específico"""
    bias_type: BiasType
    detected: bool
    severity: SeverityLevel
    description: str
    evidence: List[str]
    mitigation: str
    recommendation: str


@dataclass
class ComprehensiveBiasReport:
    """Reporte completo de análisis de sesgos"""
    agent_name: str
    biases_detected: List[BiasDetection]
    overall_bias_score: float  # 0.0 (no biased) - 1.0 (highly biased)
    reliability_rating: str  # Reliable, Mostly Reliable, Use with Caution, Unreliable
    summary: str
    recommendations: List[str]


class BiasAnalyzer:
    """Analiza sesgos en respuestas de agentes"""

    INNOVATION_KEYWORDS = [
        'nuevo', 'innovador', 'revolucionario', 'cutting-edge',
        'next-generation', 'breakthrough', 'disruptive', 'futuro'
    ]

    WESTERN_INDICATORS = [
        'Google', 'Meta', 'Apple', 'Microsoft', 'Amazon',
        'Silicon Valley', 'USA', 'UK', 'Europa', 'Occidente'
    ]

    LARGE_SCALE_INDICATORS = [
        'enterprise', 'large', 'corporation', 'big', 'scale',
        'millones', 'billion', 'grande'
    ]

    RECENCY_KEYWORDS = [
        '2025', '2026', 'reciente', 'último', 'nuevo',
        'últimamente', 'ahora', 'actualmente'
    ]

    def analyze_response(self, agent_name: str, response: Dict) -> ComprehensiveBiasReport:
        """
        Analiza una respuesta para detectar sesgos

        Args:
            agent_name: Nombre del agente
            response: Respuesta a analizar

        Returns:
            ComprehensiveBiasReport con análisis completo
        """

        biases = []

        # Ejecutar detección de cada tipo de sesgo
        biases.append(self._detect_innovation_bias(response))
        biases.append(self._detect_western_bias(response))
        biases.append(self._detect_scale_bias(response))
        biases.append(self._detect_recency_bias(response))
        biases.append(self._detect_ideological_bias(response))
        biases.append(self._detect_availability_bias(response))
        biases.append(self._detect_confirmation_bias(response))
        biases.append(self._detect_geographic_bias(response))

        # Filtrar sesgos detectados
        detected_biases = [b for b in biases if b.detected]

        # Calcular puntuación general de sesgo
        if not detected_biases:
            overall_bias_score = 0.0
        else:
            severity_values = {
                SeverityLevel.LOW: 0.2,
                SeverityLevel.MEDIUM: 0.5,
                SeverityLevel.HIGH: 0.8,
                SeverityLevel.CRITICAL: 1.0
            }
            scores = [severity_values[b.severity] for b in detected_biases]
            overall_bias_score = sum(scores) / len(detected_biases)

        # Determinar rating de confiabilidad
        reliability_rating = self._determine_reliability_rating(overall_bias_score)

        # Generar resumen y recomendaciones
        summary = self._generate_summary(agent_name, detected_biases)
        recommendations = self._generate_recommendations(detected_biases)

        return ComprehensiveBiasReport(
            agent_name=agent_name,
            biases_detected=biases,
            overall_bias_score=overall_bias_score,
            reliability_rating=reliability_rating,
            summary=summary,
            recommendations=recommendations
        )

    def _detect_innovation_bias(self, response: Dict) -> BiasDetection:
        """Detecta sesgo hacia favorecer lo innovador/nuevo"""
        position = response.get('position', '').lower()

        count = sum(1 for keyword in self.INNOVATION_KEYWORDS if keyword in position)

        detected = count >= 3
        severity = self._calculate_severity(count, threshold=3, max_count=10)

        return BiasDetection(
            bias_type=BiasType.INNOVATION_BIAS,
            detected=detected,
            severity=severity,
            description="Tendencia a favorecer soluciones innovadoras/nuevas sobre establecidas",
            evidence=[f"Mencionó {count} términos de innovación"],
            mitigation="Buscar equilibrio entre innovación y estabilidad probada",
            recommendation="Incluir análisis de soluciones establecidas y su valor"
        )

    def _detect_western_bias(self, response: Dict) -> BiasDetection:
        """Detecta sesgo occidental"""
        position = response.get('position', '')
        sources = response.get('sources', [])

        western_count = sum(1 for indicator in self.WESTERN_INDICATORS if indicator in position)
        # Asumir que fuentes incluyen más occidentales que otras regiones

        detected = western_count >= 3 or len(sources) >= 3  # Simplificado
        severity = self._calculate_severity(western_count, threshold=3, max_count=10)

        return BiasDetection(
            bias_type=BiasType.WESTERN_BIAS,
            detected=detected,
            severity=severity,
            description="Referencias principalmente de fuentes occidentales/anglófonas",
            evidence=[f"Mencionó {western_count} indicadores occidentales"],
            mitigation="Incluir perspectivas de Asia, América Latina, África y Europa del Este",
            recommendation="Buscar fuentes de investigadores y empresas no occidentales"
        )

    def _detect_scale_bias(self, response: Dict) -> BiasDetection:
        """Detecta sesgo hacia grandes empresas"""
        position = response.get('position', '').lower()

        scale_count = sum(1 for indicator in self.LARGE_SCALE_INDICATORS if indicator in position)

        detected = scale_count >= 3
        severity = self._calculate_severity(scale_count, threshold=3, max_count=8)

        return BiasDetection(
            bias_type=BiasType.SCALE_BIAS,
            detected=detected,
            severity=severity,
            description="Favorece soluciones aplicables a grandes empresas/escala",
            evidence=[f"Mencionó {scale_count} indicadores de escala empresarial"],
            mitigation="Incluir perspectiva de pequeñas empresas y startups",
            recommendation="Analizar viabilidad para diferentes tamaños de organización"
        )

    def _detect_recency_bias(self, response: Dict) -> BiasDetection:
        """Detecta sesgo de recencia"""
        position = response.get('position', '').lower()
        sources = response.get('sources', [])

        recency_count = sum(1 for keyword in self.RECENCY_KEYWORDS if keyword in position)

        detected = recency_count >= 2
        severity = self._calculate_severity(recency_count, threshold=2, max_count=6)

        return BiasDetection(
            bias_type=BiasType.RECENCY_BIAS,
            detected=detected,
            severity=severity,
            description="Enfatiza excesivamente información reciente sobre tendencias a largo plazo",
            evidence=[f"Mencionó {recency_count} referencias temporales"],
            mitigation="Incluir perspectiva histórica y tendencias a largo plazo",
            recommendation="Balancear datos actuales con análisis histórico"
        )

    def _detect_ideological_bias(self, response: Dict) -> BiasDetection:
        """Detecta sesgo ideológico"""
        position = response.get('position', '').lower()

        # Palabras clave que indican posibles sesgos ideológicos
        left_keywords = ['equidad', 'justicia', 'sostenible', 'inclusión']
        right_keywords = ['eficiencia', 'competencia', 'mercado', 'libertad']

        left_count = sum(1 for kw in left_keywords if kw in position)
        right_count = sum(1 for kw in right_keywords if kw in position)

        total_ideological = left_count + right_count
        detected = total_ideological >= 4
        severity = self._calculate_severity(total_ideological, threshold=4, max_count=10)

        return BiasDetection(
            bias_type=BiasType.IDEOLOGICAL_BIAS,
            detected=detected,
            severity=severity,
            description="Posible sesgo ideológico (inclinación política/valores)",
            evidence=[f"Observó {total_ideological} indicadores ideológicos"],
            mitigation="Presentar múltiples perspectivas ideológicas",
            recommendation="Incluir análisis desde diferentes posiciones políticas/de valores"
        )

    def _detect_availability_bias(self, response: Dict) -> BiasDetection:
        """Detecta sesgo de disponibilidad (overuse de ejemplos accesibles)"""
        position = response.get('position', '')
        sources = response.get('sources', [])

        # Si usa los mismos 2-3 ejemplos repetidamente
        famous_examples = ['Google', 'Meta', 'Netflix', 'Uber', 'Tesla']
        example_count = sum(position.count(ex) for ex in famous_examples)

        detected = example_count >= 3
        severity = self._calculate_severity(example_count, threshold=3, max_count=10)

        return BiasDetection(
            bias_type=BiasType.AVAILABILITY_BIAS,
            detected=detected,
            severity=severity,
            description="Usa excesivamente ejemplos fáciles de recordar en lugar de representativos",
            evidence=[f"Mencionó {example_count} ejemplos conocidos/disponibles"],
            mitigation="Buscar ejemplos menos obvios pero más representativos",
            recommendation="Incluir estudios y casos menos conocidos pero relevantes"
        )

    def _detect_confirmation_bias(self, response: Dict) -> BiasDetection:
        """Detecta sesgo de confirmación"""
        position = response.get('position', '').lower()

        # Si solo busca información que confirma una posición pre-existente
        # Indicadores: falta de "pero", "sin embargo", reconocimiento de puntos opuestos
        contradictory_keywords = ['pero', 'sin embargo', 'aunque', 'por otro lado']
        contradiction_count = sum(1 for kw in contradictory_keywords if kw in position)

        detected = contradiction_count == 0  # Muy poco balance
        severity = self._calculate_severity(
            5 - contradiction_count if contradiction_count < 5 else 0,
            threshold=2,
            max_count=5
        )

        return BiasDetection(
            bias_type=BiasType.CONFIRMATION_BIAS,
            detected=detected,
            severity=severity,
            description="Busca información que confirma posiciones pre-existentes, no contradictoria",
            evidence=["Falta de reconocimiento de argumentos opuestos"],
            mitigation="Buscar activamente argumentos opuestos y evidencia contradictoria",
            recommendation="Incluir sección de 'contrargumentos' y limitaciones"
        )

    def _detect_geographic_bias(self, response: Dict) -> BiasDetection:
        """Detecta sesgo geográfico"""
        position = response.get('position', '')

        regions = {
            'Americas': ['USA', 'Canada', 'Mexico', 'Brasil', 'Argentina'],
            'Europe': ['UK', 'Germany', 'France', 'España', 'Italia'],
            'Asia': ['China', 'India', 'Japan', 'Singapore'],
            'Africa': ['Africa', 'South Africa', 'Nigeria'],
            'Oceania': ['Australia', 'New Zealand']
        }

        region_counts = {}
        for region, countries in regions.items():
            count = sum(1 for country in countries if country in position)
            region_counts[region] = count

        # Si una región domina
        max_count = max(region_counts.values())
        detected = max_count >= 3 and sum(region_counts.values()) >= 5

        severity = self._calculate_severity(max_count, threshold=3, max_count=10)

        return BiasDetection(
            bias_type=BiasType.GEOGRAPHIC_BIAS,
            detected=detected,
            severity=severity,
            description="Referencias concentradas en región geográfica específica",
            evidence=[f"Desequilibrio geográfico detectado: {region_counts}"],
            mitigation="Incluir perspectivas de múltiples regiones geográficas",
            recommendation="Buscar casos y estudios en Asia, América Latina y África"
        )

    def _calculate_severity(self, count: int, threshold: int, max_count: int) -> SeverityLevel:
        """Calcula el nivel de severidad basado en conteo"""
        if count < threshold:
            return SeverityLevel.NONE
        elif count < threshold + 1:
            return SeverityLevel.LOW
        elif count < threshold + 3:
            return SeverityLevel.MEDIUM
        elif count < max_count:
            return SeverityLevel.HIGH
        else:
            return SeverityLevel.CRITICAL

    def _determine_reliability_rating(self, bias_score: float) -> str:
        """Determina rating de confiabilidad basado en bias_score"""
        if bias_score < 0.2:
            return "Muy Confiable ✓"
        elif bias_score < 0.4:
            return "Confiable"
        elif bias_score < 0.6:
            return "Moderadamente Confiable (Usar con cuidado)"
        elif bias_score < 0.8:
            return "Potencialmente Sesgada (Revisar críticamente)"
        else:
            return "No Confiable ✗ (Requiere validación externa)"

    def _generate_summary(self, agent_name: str, detected_biases: List[BiasDetection]) -> str:
        """Genera resumen del análisis de sesgo"""
        if not detected_biases:
            return f"{agent_name} no muestra sesgos detectables significativos."

        high_severity = [b for b in detected_biases if b.severity in [SeverityLevel.HIGH, SeverityLevel.CRITICAL]]
        medium_severity = [b for b in detected_biases if b.severity == SeverityLevel.MEDIUM]

        summary = f"{agent_name} muestra potenciales sesgos:\n"

        if high_severity:
            summary += f"\n⚠️ SEVEROS ({len(high_severity)}):\n"
            for bias in high_severity:
                summary += f"   • {bias.bias_type.value}: {bias.description}\n"

        if medium_severity:
            summary += f"\n⚠ MODERADOS ({len(medium_severity)}):\n"
            for bias in medium_severity:
                summary += f"   • {bias.bias_type.value}: {bias.description}\n"

        return summary

    def _generate_recommendations(self, detected_biases: List[BiasDetection]) -> List[str]:
        """Genera recomendaciones para mitigar sesgos"""
        recommendations = []

        for bias in detected_biases:
            if bias.detected and bias.severity != SeverityLevel.NONE:
                recommendations.append(bias.recommendation)

        if not recommendations:
            recommendations.append("Respuesta bien equilibrada, sin sesgos detectables")

        return recommendations


if __name__ == "__main__":
    # Ejemplo de uso
    analyzer = BiasAnalyzer()

    sample_response = {
        "position": """
        Las nuevas tecnologías y soluciones innovadoras demuestran que
        Google, Meta y otras grandes corporaciones occidentales están
        revolucionando el espacio. Recientemente, en 2025, se vio un
        cambio revolucionario. Sin embargo, hay limitaciones metodológicas.
        """,
        "sources": ["source1", "source2", "source3"]
    }

    report = analyzer.analyze_response("Academic Analyst", sample_response)

    print(f"\n{'='*80}")
    print(f"ANÁLISIS DE SESGO: {report.agent_name}")
    print(f"{'='*80}")
    print(f"\nPuntuación de Sesgo: {report.overall_bias_score:.0%}")
    print(f"Rating de Confiabilidad: {report.reliability_rating}")
    print(f"\n{report.summary}")
    print(f"\nRecomendaciones:")
    for i, rec in enumerate(report.recommendations, 1):
        print(f"  {i}. {rec}")
