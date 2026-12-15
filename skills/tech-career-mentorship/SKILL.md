---
name: super-claudio:tech-career-mentorship
description: >
  Create or update a concise, evidence-based career mentorship report and PDF from a mentee's
  résumé, LinkedIn profile, portfolio, and mentoring-session notes or transcripts. Use for the
  first career diagnosis of a new mentee, for each update after another mentoring session, and
  for the final consolidated report: Cloud, DevOps, SRE, or AI learning-gap analysis, a
  time-boxed study roadmap, verified course and lab recommendations, career and soft-skill
  guidance, and a versioned PDF history (v01, v02, ...). Trigger on "diagnóstico de carreira",
  "perfil do mentorado", "novo aluno de mentoria", "atualiza o pdf da mentoria", "v03 da
  mentoria", "mentee report". Do not assume a target role, seniority, skill gap, or behavioral
  trait that the provided evidence does not support.
---

# Tech Career Mentorship

Turn the evidence a mentor provides into one shareable PDF that the mentee can follow and the next mentor can continue. Each mentoring session produces a new numbered version; earlier versions are never overwritten.

Read these before writing anything:

- `references/pdf-structure.md`: pages, sections, page budget per stage.
- `references/versioning.md`: folder layout, version naming, history and comparison files.
- `references/resources.md`: where to look for courses and labs, and how to verify them.
- `templates/exemplo-conteudo.json`: a complete fictional report in the expected format.

## Local examples (optional, private)

Past mentees' folders (`~/Downloads/mentoria-*/` by default, see `references/versioning.md`, or a path the mentor names) are the style reference. If any exist, open the most recent PDF and its `fontes/` before drafting a new mentee's report, and match its tone, density and layout. Those files contain real mentees' personal data: read them for style only, never copy their facts into another mentee's report, and never commit, upload or quote them outside that machine.

## Inputs and stages

Accept any mix of: CV (PDF, DOCX, text), LinkedIn URL or export, portfolio/GitHub, session notes, meeting summaries, full transcripts, a previous report, and goals or constraints the mentee shared (study time, preferred cloud, wish to stay technical or move to management). If LinkedIn requires sign-in, ask for an export or pasted sections instead of guessing. If one detail is missing, proceed and list it as an open question.

Write in the user's language; default to concise Brazilian Portuguese. The PDF is shared with the mentee from the first version: address them directly ("você"), frame gaps as next steps, and keep notes meant only for the mentor out of the PDF (put them in your reply or in `HISTORICO.md`).

Pick the stage from the material:

1. **Initial diagnosis (v01):** no prior report. Profile from CV/LinkedIn, preliminary gaps *to validate*, open questions for the first session. No settled roadmap while the direction or study time is unknown.
2. **Session update (v02, v03, ...):** a prior version exists and new session material arrived. Start from the latest version's content file, add the new evidence, revise assumptions, and keep everything the mentor did not ask to remove.
3. **Final consolidation:** the cycle is ending. Consolidate decisions, owners, review dates, career plan and readings; keep unresolved items visible. This stage may use more pages (see `references/pdf-structure.md`).

When the user says "redo" or "regenerate", treat it as an update if a prior version exists.

## Reading the career direction

SRE, Cloud Engineer, DevOps and Platform Engineer overlap heavily: one professional commonly does all of them, and it is normal to present oneself with several in one headline (e.g. "SRE & Cloud Engineer | AWS | DevOps | CI/CD | IaC"). When a CV, a LinkedIn profile and a headline name different titles from this family, read them as one direction written in different words, not as an inconsistency or an undefined target. State the direction (e.g. "SRE & Cloud Engineer em AWS, com práticas DevOps") and, at most, suggest one shared title for all materials. Treat a different seniority word in the titles (Júnior vs. Pleno) as a separate point about level, checked against evidence. Mark the direction "a confirmar" only when the materials point to genuinely different fields (e.g. cloud operations vs. data science vs. a non-technical career).

## Before drafting an update: plan first

For every update, first tell the mentor in a few lines what the new material changes: what will be added, what will be condensed, what (if anything) would be removed and why, and the resulting page count. Proceed once they agree, unless they already asked you to go ahead. Mentors care about not losing items they liked; nothing leaves the report silently.

## Evidence rules

- Keep four kinds of information distinct and labeled: **documented** (CV/LinkedIn/portfolio), **reported by the mentee** (with session number, e.g. "relato 3"), **mentor observation**, and **inference to validate**.
- Seniority is a tentative estimate from responsibilities, autonomy, complexity and impact, never a verdict from years or job title. Say it is a mentoring hypothesis, to be checked against the company's own criteria.
- A skill missing from the CV is "not evidenced in the material", not a lack of knowledge.
- Do not infer personality, motivation, English level, or behavior from writing style. Use only what the sessions showed; otherwise leave a question.
- Reported progress is "relatado", not "concluído", until there is an artifact (repo, runbook, dashboard, certificate).
- Never promise jobs, promotions, salaries or fixed timelines.
- Quote little; summarize. Do not reproduce the CV.

## Technical roadmap

- Tie every theme to the stated target (commonly Cloud, DevOps, SRE, platform, practical AI). Skip themes that do not serve it.
- **Size the plan to the real study time.** Ask for it if unknown. Example: 1 h/day ≈ 5 h/week ≈ 260 h/year, which fits a 12-month plan, not 6. Show each block with weeks and hours (e.g. "6 sem. / 30 h"), and say the plan is reviewed after 30 days and may run longer.
- **Order by dependency and by what the mentee already uses at work.** A typical base sequence for an operations profile: Linux/networking/troubleshooting → Git and containers → Kubernetes → observability/SRE → Python/Bash → CI/CD → Cloud → system design/reliability → Terraform/IaC, with AI as a study copilot from day one. Move a theme up when the mentee uses it daily; say that practicing it earlier counts toward its block.
- Each block ends with a **verifiable deliverable** (runbook, lab repo with README, dashboard + alert, pipeline that fails then passes, diagram, postmortem).
- Suggest a weekly split of the hours (e.g. 2 h content + 2 h labs + 1 h review/career/English) so career work does not add hours.
- AI is a technical skill, not a soft skill: learn with it, but repeat commands without it; never paste secrets or client data into external tools.

## Courses, labs and resources

Follow `references/resources.md`. In short: research live pages every time (no remembered URLs), put the TBX Tech catalog first when it has a matching course, add official provider paths and hands-on labs, and give 3-5 options per theme with access notes (free, free with sign-up, subscription, paid, certification paid). When the mentee sends a course they found, read its syllabus and say whether it fits the plan, which parts to prioritize, and its real duration. Every link in the PDF must be clickable and checked; write the check date.

## Career and soft skills

From the sessions, not from assumptions: CV and LinkedIn edits (bullets with technology + action + result or stated limit), 1:1 with the manager (expectations, criteria for the next level, priorities, autonomy, review date), making contributions visible, collaboration, English in real situations, interviews. For the final report, a 7-14/30/60/90-day career plan with owners and evidence works well. Dates are proposals unless the mentee and mentor agreed on them.

## Build the PDF

1. Set up the mentee folder as in `references/versioning.md`.
2. Write the content as JSON in `fontes/conteudo-vNN.json`, following `templates/exemplo-conteudo.json`. For an update, copy the previous version's JSON and edit it.
3. Render with the bundled script (needs `pip install reportlab`):
   `python3 <skill>/scripts/gerar_pdf.py fontes/conteudo-vNN.json versoes/<Nome>-vNN-AAAA-MM-DD.pdf`
   Set `meta.max_pages`; the script fails when the page budget is exceeded. Cut repeated context before shrinking text.
   If the script cannot run in your environment, produce the same structure with any PDF tool, keeping the same sections, labels and A4 layout.
4. Check the result: render the pages to images and look at them (clipping, table wrapping, empty half pages, footer "n / total"), and confirm links are clickable.
5. Update `HISTORICO.md` and write `Comparacao-vNN-1-vNN.md` (added / changed / condensed / removed and why / checks done). Confirm previous versions are untouched.
6. Report to the mentor: files created, what changed, open assumptions, which links were verified today and which keep older check dates.

## Privacy

CVs, LinkedIn data, transcripts and reports are sensitive personal data. Use them only for this mentee's report. Omit phone, address, personal email and documents unless asked. Keep the mentee folder local; do not upload source material to external services; never put real mentee material in a shared or public repository (including this skill's repository).
