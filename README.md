# Linguagem Simples na prática — catálogo de exemplos (TCC)

Catálogo de exemplos de Linguagem Simples (LS) em telas de projetos da disciplina de Interação Humano-Computador (UFF), analisadas com o Guia de Linguagem Simples da ABEP-TIC.

**Site:** https://zygelle.github.io/evidencias-tcc-ls-ihc/

## Organização

```
index.html                 página do catálogo
dados.js                   exportação literal da planilha de análise (não editar à mão)
ferramentas/gerar_dados.py gera dados.js a partir da planilha (.xlsx)
evidencias/2026.1/         telas usadas como evidência no semestre 2026.1
evidencias/2025.1/         telas usadas como evidência no semestre 2025.1
evidencias/2024.2/         telas usadas como evidência no semestre 2024.2
```

Cada imagem corresponde a uma ou mais linhas da [planilha de análise](https://docs.google.com/spreadsheets/d/1EBCghHWyEKUT2rW_moCaBpnr76fCBGMa/edit?usp=sharing&ouid=106860524203041933866&rtpof=true&sd=true) (abas `2026.1`, `2025.1`, `2024.2`).

## Atualizar os dados do catálogo

```bash
pip install openpyxl
python3 ferramentas/gerar_dados.py caminho/planilha_analise.xlsx
```
