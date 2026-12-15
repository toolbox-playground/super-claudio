# Mentorship PDF Structure

A4, selectable text, clickable links, quiet navy/teal palette, no logo. `scripts/gerar_pdf.py` produces this layout from JSON; `templates/exemplo-conteudo.json` shows every block in use.

## Page budget by stage

| Stage | Pages | Typical content |
|---|---|---|
| Initial diagnosis (v01) | 2 | Profile + preliminary gaps to validate + questions for session 1 |
| Session updates (v02 onward) | 3 | Diagnosis, roadmap, resources (career table joins page 1 or 3) |
| Final consolidation | up to 5 | Diagnosis, roadmap, resources, 90-day career plan, readings and closing |

Go past the budget only when the mentor agrees. Remove repeated context and condense wording before shrinking type; keep body text at 8 pt or larger.

## Every page

- Header band and running header "MENTORIA DE CARREIRA TECH".
- Eyebrow (stage and version, e.g. "PERFIL E DIAGNÓSTICO DE CARREIRA | V01" or "ATUALIZAÇÃO APÓS O 3º ENCONTRO | V03"), a short human title, one-line subtitle with name, date, and what the page is based on.
- Page 1 title is **Seu próximo passo na carreira** in every version, the first one included. Never frame the document as an onboarding ("ponto de partida", "preparação"): from v01 it is a career profile and diagnosis.
- Footer: `<Nome> | VNN - <stage> | <date>` and `n / total`.

## Page 1 — Diagnosis

1. Two-column table: **Direção** (the direction read from CV/LinkedIn/sessions; overlapping titles such as SRE, Cloud and DevOps are one direction, see SKILL.md) | **Tempo disponível** (study time and horizon).
2. **Perfil e diagnóstico de carreira** (v01) or **Perfil e diagnóstico acumulado** (later versions): one-paragraph summary of the CV, then **Diagnóstico técnico atual**, a table **Base comprovada / Evidência e origem | Leitura para a mentoria**. Each evidence row names its origin ("CV", "relato 2", "observação do mentor") and each reading says what is confirmed, what to validate, and what is not evidenced.
3. **Senioridade e posicionamento:** one small paragraph, tentative and evidence-based.
4. **O que muda com este encontro** (updates) or **Perguntas para o primeiro encontro** (v01): 3 prioritized actions.
5. A callout explaining how to read the document.

## Page 2 — Technical roadmap

- Table **Sem. | Duração | Tema | Foco e evidência de aprendizagem**, one row per block, weeks and hours that add up to the plan (e.g. 52 weeks / 260 h at 5 h/week). Each row ends with a deliverable.
- Weekly routine line (how the hours split), review after 30 days, "nenhum bloco tem conclusão comprovada" until proven.
- Short paragraphs for immediate application: one priority exercise, AI as copilot (with data-safety rules), automation/portfolio, verdicts on courses the mentee brought.

For v01 with unknown direction or time, replace the full table with **Lacunas preliminares a validar**: 2-4 conditional themes and the question that would settle each.

## Page 3 — Resources (and career, in mid-cycle versions)

- Table **Tema | Recursos clicáveis | Tempo | Acesso / como usar**, links separated by " • ", TBX first when applicable.
- Footnote with check dates and what was not tested.
- Mid-cycle: a **Carreira e soft skills** table (**Tema | Evidência / nota do mentor | Ação sugerida**) for CV/LinkedIn, 1:1, English, AI use, communication, plus **Compromissos e pendências** (**Ação | Responsável | Revisão**). Only agreements that were actually made go in as commitments; the rest are suggestions.

## Last section of every version — Fontes consultadas

End the PDF with **Fontes consultadas**: the documents received (by type, not by file path) and every page consulted for the diagnosis as clickable links (LinkedIn profile and the detail pages read, portfolio/Medium/GitHub articles, catalogs), plus the consultation dates. Course and lab links stay in the resources table; this list is about the mentee's own material, so the mentor can check where each statement came from.

## Pages 4-5 — Final consolidation only

- **Plano de carreira de 90 dias:** table **Quando (7-14 / 30 / 60 / 90 dias) | O que fazer | Evidência / responsável**.
- **Roteiro curto para a 1:1:** expectations, priorities and autonomy, growth and review date, as questions the mentee can ask.
- **Hábitos de comunicação e posicionamento:** communication, understanding the business, English, CV/LinkedIn/market.
- **Leituras e cursos:** table **Janela sugerida | Recurso / acesso | Aplicação**; an optional library for later; mark titles cited without a precise reference as "a confirmar".
- **Fechamento:** what the mentee owns, what the mentors still owe (materials promised), continuity (next check-in suggested, not scheduled unless it was).

## Wording examples

- Evidence: "Relato 2: criou um fluxo que filtra alertas de e-mail para o canal do time."
- Inference: "Sugere iniciativa em automação; impacto ainda não medido."
- Unknown: "O material não indica a nuvem principal; definir no próximo encontro."
- Gap: "Kubernetes não evidenciado no CV: gap a validar, não ausência de conhecimento."
- Resource note: "Material gratuito; certificação paga (consultado em DD/MM/AAAA)."
