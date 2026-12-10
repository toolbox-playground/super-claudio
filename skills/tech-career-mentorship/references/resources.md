# Courses, labs and learning resources

Research live pages every time. The lists below are places to **look**, not links to paste: open each page, confirm it matches the theme, and read its current access conditions before recommending it.

## Order of preference per theme

1. **TBX Tech catalog** (`https://treinamentos.tbxtech.com.br/catalog/`): search for a course on the theme first. Include it first when the page exists and fits; note "assinatura", "gratuito com matrícula", etc. as the page states. If the page cannot be reached, say so; never invent a TBX course.
2. **Official provider paths:** Google Cloud Skills (skills.google), Microsoft Learn, AWS Skill Builder, Kubernetes docs, Grafana tutorials, HashiCorp tutorials, GitHub Docs, Docker docs.
3. **Hands-on labs and challenges** (prefer these for troubleshooting practice):
   - Linux and shell: OverTheWire (Bandit), SadServers (troubleshooting scenarios, Linux/Kubernetes).
   - Kubernetes: Girus (local labs), KodeKloud free labs and Kubernetes challenges, Killercoda.
   - System design for cloud/Kubernetes: Strigus sandbox.
   - Coding practice: Coddy, HackerRank interview prep kits.
   - SRE reading: Google SRE book and SRE Workbook (Monitoring, Implementing SLOs, Eliminating Toil, Postmortem culture).
4. **Paid platforms** (Udemy, etc.) only when the mentee already has them or nothing free fits; say they are paid.

Aim for 3-5 options per theme, one marked as the main one. More is fine for labs, as long as the table stays readable.

## Access notes

Distinguish exactly: free; free with sign-up; free tier + paid plan; subscription; paid course; free material with paid certification; credits that expire. Never call a certification free unless the page says so. Write the check date ("consultado em DD/MM/AAAA") in the resources page footnote; links kept from an earlier version keep their older date.

## Courses the mentee brings

When the mentee or mentor sends a course link: open the syllabus, list what it covers, its total video duration, prerequisites, and say whether it serves the current roadmap block, which sections to prioritize, and whether two courses overlap. Record the verdict in the report (e.g. "prioritário", "eletivo", "não agora").

## Link check

Before rendering, check that each URL loads and is the named resource (a quick HTTP status check plus a look at the page title). Replace dead links, record the change in the comparison file, and keep the URL list in `fontes/links-vNN.json` when practical. Do not claim enrollment, labs or purchases were tested unless they were.
