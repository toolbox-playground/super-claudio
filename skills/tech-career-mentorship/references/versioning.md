# Versioning and the mentee folder

Every mentoring session produces a new, numbered, immutable PDF. The mentor must be able to open v03 next to v04 and see that nothing they liked disappeared without being asked.

## Folder layout

Default: one folder per mentee directly in `~/Downloads/`, named `mentoria-<apelido>` with the name the mentor uses for the mentee (e.g. `mentoria-germano`). Use another root if the mentor names one. Sibling `mentoria-*` folders are earlier mentees and serve as private style references.

```
~/Downloads/
  mentoria-<apelido>/
    entrada/                 # CV, LinkedIn export, notes, transcripts as received
    versoes/
      <Nome>-v01-AAAA-MM-DD.pdf
      <Nome>-v02-AAAA-MM-DD.pdf
    fontes/
      conteudo-v01.json      # editable source of each version
      conteudo-v02.json
      links-vNN.json         # optional: URLs checked, status, date
    HISTORICO.md
    Comparacao-v01-v02.md
  mentoria-<outro-aluno>/    # earlier mentees: private style reference only
```

## Rules

1. Numbers are two digits (`v01`, `v02`, ...). Date is the session date the version reflects.
2. Never overwrite or edit a file in `versoes/`. A correction becomes a new version.
3. Each new version starts from the previous `conteudo-vNN.json`, not from scratch.
4. Preserve existing items (resources, links, decisions, deliverables) unless the mentor asked to remove them or they are wrong (e.g. a dead link: replace it and say so). If the page budget forces cuts, condense wording first; propose removals to the mentor before making them.
5. Keep every URL from the previous version unless removed on purpose; list removed or replaced URLs in the comparison file.
6. An optional convenience copy (e.g. `<aluno>/atual.pdf`) is updated only after the new version is saved and checked. The numbered file is the record.

## HISTORICO.md

One entry per version:

```markdown
## v03 — 17/10/2026
- Atualização após o 3º encontro: <what changed in one or two lines>.
- Preservado: <what was kept>. Removido/substituído: <item and reason, or "nada">.
- Links: <N> URLs únicas; novos conferidos em <data>; demais mantêm a data anterior.
- Conferido: <N> páginas renderizadas, links clicáveis, versões anteriores intactas.
- Fonte: fontes/conteudo-v03.json. Comparativo: Comparacao-v02-v03.md.
```

## Comparacao-vXX-vYY.md

Sections: **Estrutura** (one line per page), **Acrescentado ou atualizado**, **Preservado e condensado**, **Removido ou substituído (e por quê)**, **Conferências e limites** (pages inspected, links checked and date, what was not tested, e.g. enrollments or prices).

An optional integrity check for earlier PDFs: record `shasum -a 256 versoes/*.pdf` in the history and compare it on the next update.
