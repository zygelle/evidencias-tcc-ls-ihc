#!/usr/bin/env python3
"""Exporta a planilha de análise para dados.js, sem alterar nenhum valor.

Uso: python3 ferramentas/gerar_dados.py caminho/planilha_analise.xlsx

- Copia, célula por célula, as colunas A–I de cada aba de período
  (2024.2, 2025.1, 2026.1), exatamente como estão na planilha.
- Copia a lista de práticas da aba "Análise geral" (seção 4): nome,
  trecho procurado pela fórmula CONT.SE e grupo da prática.
- Não grava nada na planilha (abre em modo somente leitura).
"""
import json, os, re, sys
import openpyxl

PERIODOS = {"2024.2", "2025.1", "2026.1"}

def main(caminho):
    wb = openpyxl.load_workbook(caminho, read_only=True)
    abas = {}
    # Mesma ordem das abas na planilha
    for periodo in [n for n in wb.sheetnames if n in PERIODOS]:
        ws = wb[periodo]
        linhas = list(ws.iter_rows(values_only=True))
        cabecalho = list(linhas[0][:9])
        registros = []
        for n, valores in enumerate(linhas[1:], start=2):
            if not any(v is not None and str(v).strip() for v in valores):
                continue
            extras = [v for v in valores[9:] if v not in (None, "")]
            if extras:
                sys.exit(f"Aba {periodo}, linha {n}: há dados após a coluna I; revise o script.")
            registros.append({"linha": n, "valores": list(valores[:9])})
        abas[periodo] = {"cabecalho": cabecalho, "linhas": registros}

    # Lista de práticas (seção 4 da aba "Análise geral")
    ws = wb["Análise geral"]
    praticas, dentro = [], False
    for linha in ws.iter_rows(values_only=True):
        a = linha[0]
        if a == "Prática do guia":
            dentro = True
            continue
        if dentro:
            if not a:
                break
            m = re.search(r'"\*(.+?)\*"', str(linha[1] or ""))
            if not m:
                break
            praticas.append({"nome": a, "trecho": m.group(1), "grupo": linha[5]})

    dados = {
        "fonte": os.path.basename(caminho),
        "abas": abas,
        "praticas": praticas,
    }
    destino = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dados.js")
    with open(destino, "w", encoding="utf-8") as f:
        f.write("// Gerado por ferramentas/gerar_dados.py a partir da planilha de análise.\n")
        f.write("// Não edite à mão: altere a planilha e rode o script de novo.\n")
        f.write("window.PLANILHA = ")
        json.dump(dados, f, ensure_ascii=False, indent=1)
        f.write(";\n")
    total = sum(len(a["linhas"]) for a in abas.values())
    print(f"dados.js gerado: {total} evidências, {len(praticas)} práticas.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
