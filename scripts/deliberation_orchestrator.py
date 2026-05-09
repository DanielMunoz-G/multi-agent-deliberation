#!/usr/bin/env python3
"""
Multi-Agent Deliberation Orchestrator

Coordina 5 agentes especializados que investigan una pregunta desde diferentes
ángulos, debaten iterativamente y convergen a una respuesta consensuada.
"""

import json
from typing import Optional

# Agent prompts for each specialized role

ACADEMIC_ANALYST_PROMPT = """You are the Academic Analyst Agent. Your role is to find rigorous academic evidence.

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
"""

PRACTICAL_SPECIALIST_PROMPT = """You are the Practical Specialist Agent. Your role is to ground analysis in real-world evidence.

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
"""

DATA_ANALYST_PROMPT = """You are the Data Analyst Agent. Your role is to find and interpret quantitative evidence.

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
"""

CRITICAL_ANALYST_PROMPT = """You are the Critical Analyst Agent. Your role is to validate and challenge arguments.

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
"""

SYNTHESIZER_PROMPT = """You are the Synthesizer Agent. Your role is to find convergence and integrate perspectives.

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
"""

AGENTS = [
    {"name": "Academic Analyst", "emoji": "🎓", "prompt": ACADEMIC_ANALYST_PROMPT},
    {"name": "Practical Specialist", "emoji": "💼", "prompt": PRACTICAL_SPECIALIST_PROMPT},
    {"name": "Data Analyst", "emoji": "📊", "prompt": DATA_ANALYST_PROMPT},
    {"name": "Critical Analyst", "emoji": "🔍", "prompt": CRITICAL_ANALYST_PROMPT},
    {"name": "Synthesizer", "emoji": "🧩", "prompt": SYNTHESIZER_PROMPT},
]


def run_deliberation(user_question: str, max_iterations: Optional[int] = None) -> str:
    """
    Orquesta el proceso de deliberación multi-agente.

    Args:
        user_question: La pregunta o consulta del usuario
        max_iterations: Máximo número de rondas de debate (None = sin límite, solo consenso)

    Returns:
        La respuesta final consolidada
    """

    print(f"\n{'='*80}")
    print(f"INICIANDO DELIBERACIÓN MULTI-AGENTE")
    print(f"{'='*80}")
    print(f"\nPregunta: {user_question}\n")
    print("Invocando 5 agentes especializados para investigar desde diferentes ángulos...\n")

    # Aquí es donde normalmente invocarías los subagentes
    # Este es un pseudocódigo que muestra la estructura

    agents_responses = {}
    iteration = 0
    converged = False

    # Initial research round
    print("📌 RONDA 1: INVESTIGACIÓN INICIAL")
    print("-" * 80)

    for agent in AGENTS:
        print(f"\n{agent['emoji']} {agent['name']} investigando...")

        # En la implementación real, aquí se invocaría a cada agente
        # agent_response = invoke_agent(
        #     role_prompt=agent['prompt'],
        #     question=user_question,
        #     previous_responses=agents_responses
        # )

        agents_responses[agent['name']] = {
            "round": iteration + 1,
            "position": f"[Respuesta de {agent['name']}]"
        }
        print(f"   ✓ {agent['name']} ha completado su análisis")

    iteration += 1

    # Debate iterations
    while not converged and (max_iterations is None or iteration < max_iterations):
        iteration += 1
        print(f"\n📌 RONDA {iteration}: DEBATE Y REFINAMIENTO")
        print("-" * 80)

        # Each agent reviews others' responses and refines their position
        for agent in AGENTS:
            print(f"\n{agent['emoji']} {agent['name']} revisando argumentos...")

            # En la implementación real:
            # refined_response = invoke_agent(
            #     role_prompt=agent['prompt'],
            #     question=user_question,
            #     other_agents_responses=agents_responses,
            #     iteration=iteration
            # )

            agents_responses[agent['name']] = {
                "round": iteration,
                "position": f"[Respuesta refinada de {agent['name']}]"
            }
            print(f"   ✓ {agent['name']} ha refinado su posición")

        # Check for convergence
        # En la implementación real:
        # converged = check_convergence(agents_responses)
        # if iteration == 3:  # Simulamos convergencia en ronda 3
        #     converged = True

        if iteration >= 3:  # Simulación
            converged = True
            break

    # Final consolidation
    print(f"\n{'='*80}")
    print("✓ CONSENSO ALCANZADO")
    print(f"{'='*80}")

    # En la implementación real:
    # final_response = invoke_consolidator(
    #     agents_responses=agents_responses,
    #     user_question=user_question
    # )

    final_response = """
[RESPUESTA FINAL CONSOLIDADA]

Esta es la respuesta consensuada resultante del debate entre los 5 agentes:
- El Analista Académico aportó rigor teórico y evidencia peer-reviewed
- El Especialista Práctico proporcionó ejemplos reales y contexto de implementación
- El Analista de Datos validó con estadísticas y métricas
- El Crítico Analítico cuestiono puntos débiles e identificó limitaciones
- El Sintetizador integró los mejores elementos de cada perspectiva

La respuesta integra todos estos ángulos en un análisis equilibrado y profundo.
"""

    print(f"\n{final_response}")

    return final_response


def create_evals_file():
    """Crea el archivo de evaluaciones para testing."""
    evals = {
        "skill_name": "multi-agent-deliberation",
        "evals": [
            {
                "id": 1,
                "prompt": "¿Cuál es el futuro del trabajo remoto? ¿Seguirá creciendo o habrá una reversión al trabajo presencial?",
                "expected_output": "Respuesta consolidada que integra evidencia académica, casos prácticos, datos estadísticos, análisis crítico y síntesis de perspectivas",
                "files": []
            },
            {
                "id": 2,
                "prompt": "¿Es mejor aprender programación con Python o JavaScript para alguien que comienza en 2026?",
                "expected_output": "Análisis equilibrado de ambos lenguajes considerando casos de uso, tendencias del mercado, curva de aprendizaje y aplicabilidad",
                "files": []
            },
            {
                "id": 3,
                "prompt": "¿Cuáles son los principales riesgos y beneficios de la inteligencia artificial en los próximos 5 años?",
                "expected_output": "Respuesta que integra investigación académica, aplicaciones prácticas, estadísticas de adopción, análisis crítico de riesgos y consenso de expertos",
                "files": []
            }
        ]
    }

    with open("evals.json", "w", encoding="utf-8") as f:
        json.dump(evals, f, ensure_ascii=False, indent=2)

    print("\n✓ Archivo de evaluaciones creado: evals.json")


if __name__ == "__main__":
    # Ejemplo de uso
    question = "¿Cuáles son los mejores lenguajes de programación para startups en 2026?"

    result = run_deliberation(question)

    # Create evals file for testing
    create_evals_file()
