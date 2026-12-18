# -*- coding: utf-8 -*-
"""Ficha tecnica Blaze Burger - usa SOMENTE dados fornecidos pelo proprietario
e precos do site ja existentes em blazeburger-main/servidor.js.
Alface (maço sem rendimento), abacaxi, taxas, mao de obra e desperdico: PENDENTES.
"""
import csv, os

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

# Unit costs (R$) derived directly from purchase prices
U = {
    "carne_trad_120g": 120/1000*22.00,
    "carne_smash_50g": 50/1000*22.00,
    "pao": 1.40,
    "queijo_25g": 25/1000*40.00,          # faixa 20-30g => 0.80-1.20
    "bacon_40g": 40/1000*40.00,
    "cheddar_50g": 50/1200*30.00,
    "tomate_50g": 50/1000*14.00,
    "cebola_20g": 20/1000*9.00,
    "molho_30ml": 30/1000*10.00,
    "ketchup_30ml": 30/1500*25.00,
    "potinhos_2": 2*0.12,
    "saco": 1.05,                          # faixa 1.00-1.10
    "caixinha": 1.20,
    "batata_norm_200g": 200/1000*(30.00/2),
    "batata_crin_200g": 200/1000*(40.00/2),
    "refri_lata": 4.00,
    "refri_1l": 8.00,
}
VARIACAO_BURGER = 0.25  # queijo +-0.20 + saco +-0.05, por sanduiche

def burger(n_patty_trad=0, n_smash=0, bacon=False, cheddar=False, tomate=False, cebola=True):
    c = n_patty_trad*U["carne_trad_120g"] + n_smash*U["carne_smash_50g"]
    c += U["pao"] + U["queijo_25g"] + U["molho_30ml"] + U["ketchup_30ml"] + U["potinhos_2"] + U["saco"]
    if bacon: c += U["bacon_40g"]
    if cheddar: c += U["cheddar_50g"]
    if tomate: c += U["tomate_50g"]
    if cebola: c += U["cebola_20g"]
    return c  # SEM alface (pendente)

BURGERS = {
    "Classico":              burger(n_patty_trad=1, tomate=True),
    "Caramelizado":          burger(n_patty_trad=1, tomate=True),  # cebola caramelizada qtde extra: pendente
    "Bacon com cheddar":     burger(n_patty_trad=1, bacon=True, cheddar=True, tomate=True),
    "Smash duplo":           burger(n_smash=2, bacon=True, cheddar=True, tomate=False),
    "Especial caramelizado (2 carnes trad)":   burger(n_patty_trad=2, tomate=True),
    "Especial bacon com cheddar (2 carnes trad)": burger(n_patty_trad=2, bacon=True, cheddar=True, tomate=True),
    "Smash especial triplo": burger(n_smash=3, bacon=True, cheddar=True, tomate=False),
}
PORTIONS = {
    "Batata frita normal": U["batata_norm_200g"] + U["caixinha"],
    "Batata normal c/ cheddar e bacon": U["batata_norm_200g"] + U["cheddar_50g"] + U["bacon_40g"] + U["caixinha"],
    "Batata crinkle": U["batata_crin_200g"] + U["caixinha"],
    "Batata crinkle c/ cheddar e bacon": U["batata_crin_200g"] + U["cheddar_50g"] + U["bacon_40g"] + U["caixinha"],
}
COMBOS = {  # composicao iFood do documento; +1 saco externo por combo
    "Classico Individual": (["Classico"], "Batata frita normal", "lata"),
    "Classico Casal": (["Classico","Classico"], "Batata frita normal", "1l"),
    "Smash Individual": (["Smash especial triplo"], "Batata crinkle c/ cheddar e bacon", "lata"),
    "Smash Casal": (["Smash especial triplo","Smash duplo"], "Batata crinkle c/ cheddar e bacon", "1l"),
    "Amor & Bacon": (["Bacon com cheddar","Bacon com cheddar"], "Batata normal c/ cheddar e bacon", "1l"),
}
def combo_cost(items, portion, drink):
    return sum(BURGERS[i] for i in items) + PORTIONS[portion] + U["refri_lata" if drink=="lata" else "refri_1l"] + U["saco"]
COMBO_COSTS = {k: combo_cost(*v) for k, v in COMBOS.items()}

PRICE_IFOOD = {
    "Classico":19.99,"Caramelizado":21.99,"Bacon com cheddar":23.99,"Smash duplo":26.99,
    "Especial caramelizado (2 carnes trad)":26.99,"Especial bacon com cheddar (2 carnes trad)":28.99,
    "Smash especial triplo":31.99,
    "Batata frita normal":15.99,"Batata normal c/ cheddar e bacon":18.99,
    "Batata crinkle":17.99,"Batata crinkle c/ cheddar e bacon":19.99,
    "Classico Individual":44.99,"Classico Casal":54.99,"Smash Individual":54.99,"Smash Casal":89.99,"Amor & Bacon":59.99,
}
PRICE_SITE = {  # servidor.js (CONFIG.cardapio)
    "Classico":16.99,"Caramelizado":19.99,"Bacon com cheddar":19.99,"Smash duplo":24.99,
    "Especial caramelizado (2 carnes trad)":24.99,"Especial bacon com cheddar (2 carnes trad)":24.99,
    "Smash especial triplo":29.99,
    "Batata frita normal":14.99,"Batata normal c/ cheddar e bacon":17.99,
    "Batata crinkle":17.99,"Batata crinkle c/ cheddar e bacon":19.99,
    "Classico Individual":36.99,"Classico Casal":44.99,"Smash Individual":49.99,"Smash Casal":79.99,"Amor & Bacon":54.99,
}
SITE_NAME = {  # nome equivalente no site, p/ conferencia
    "Especial caramelizado (2 carnes trad)":"Supremo Caramelizado",
    "Especial bacon com cheddar (2 carnes trad)":"Supremo Bacon com Cheddar",
    "Smash especial triplo":"Smash Supremo Triplo",
}
ALL_COSTS = {**BURGERS, **PORTIONS, **COMBO_COSTS}

def margin(price, cost): return price-cost, (price-cost)/price*100

rows = []
for name, cost in ALL_COSTS.items():
    for canal, prices in (("iFood", PRICE_IFOOD), ("Site proprio", PRICE_SITE)):
        if name in prices:
            m, pct = margin(prices[name], cost)
            rows.append({"produto": name, "canal": canal, "preco_venda": round(prices[name],2),
                         "custo_conhecido": round(cost,2), "margem_bruta_sobre_custo_conhecido": round(m,2),
                         "margem_pct": round(pct,1)})

def tbl(title, items, prices_ifood, prices_site):
    lines = [f"### {title}", "", "| Produto | Custo conhecido* | Margem iFood (R$ / %) | Margem site (R$ / %) |", "|---|---|---|---|"]
    for n in items:
        mi = margin(prices_ifood[n], ALL_COSTS[n]); ms = margin(prices_site[n], ALL_COSTS[n])
        lines.append(f"| {n} | R$ {ALL_COSTS[n]:.2f} | R$ {mi[0]:.2f} ({mi[1]:.1f}%) | R$ {ms[0]:.2f} ({ms[1]:.1f}%) |")
    return lines

md = []
md.append("# Blaze Burger — Ficha técnica, custos e margens (custo conhecido)")
md.append("")
md.append("Gerado em 2026-12-15 a partir do documento de custos enviado pelo proprietario e dos precos do site em `blazeburger-main/servidor.js`. **Nenhum preco ou quantidade foi inventado.**")
md.append("")
md.append("> **FATURAMENTO NAO E LUCRO.** Margem abaixo = preco - custo de producao CONHECIDO. Nao inclui: alface (maco sem rendimento informado), abacaxi, taxas/comissao iFood, taxa de cartao/Pix, mao de obra, desperdicio/perdas, combustible/entrega alem do fixo mensal. Logo, o lucro liquido real sera MENOR que a margem bruta aqui.")
md.append("")
md.append("**Premissas explicitas (corrigir se estiverem erradas):**")
md.append("1. Queijo tradicional 25 g (ponto medio de 20-30 g; faixa R$ 0,80-1,20). 2. Saco craft R$ 1,05 (faixa 1,00-1,10). Variacao por sanduiche: +/- R$ 0,25. 3. Cheddar (50 g) e ADICIONAL ao queijo tradicional, conforme o documento. 4. Cebola 20 g nos lanches com cebola; quantidade EXTRA da cebola caramelizada: pendente. 5. Alface EXCLUIDA do custo (pendente) — todos os custos estao subestimados pelo valor da alface. 6. Combos: custo de cada burger (com sua embalagem) + porcao (com caixinha) + bebida + **1 saco externo** por combo, sem duplicar. 7. 'Especial/Supremo' = 2 carnes tradicionais (conforme descricoes do site); 'Smash triplo' = 3 carnes smash de 50 g. Demais ingredientes contados 1x por sanduiche vendido. 8. Precisao: o documento-fonte esta intitulado 'GK HAMBURGUERIA' — confirmar se e a mesma operacao da Blaze Burger antes de aplicar em decisoes.")
md.append("")
md.append("## Custos unitarios dos ingredientes (derivados dos precos de compra)")
md.append("")
md.append("| Ingrediente | Base | Custo por uso |")
md.append("|---|---|---|")
for k, v in [
    ("Carne trad. 120 g", U["carne_trad_120g"]), ("Carne smash 50 g", U["carne_smash_50g"]),
    ("Pao", U["pao"]), ("Queijo 25 g", U["queijo_25g"]), ("Bacon 40 g", U["bacon_40g"]),
    ("Cheddar 50 g", U["cheddar_50g"]), ("Tomate 50 g", U["tomate_50g"]), ("Cebola 20 g", U["cebola_20g"]),
    ("Molho da casa 30 ml", U["molho_30ml"]), ("Ketchup 30 ml", U["ketchup_30ml"]),
    ("2 potinhos", U["potinhos_2"]), ("Saco craft", U["saco"]), ("Caixinha de batata", U["caixinha"]),
    ("Batata normal 200 g", U["batata_norm_200g"]), ("Batata crinkle 200 g", U["batata_crin_200g"]),
    ("Refrigerante lata (custo)", U["refri_lata"]), ("Refrigerante 1L (custo)", U["refri_1l"])]:
    md.append(f"| {k} | conforme documento | R$ {v:.2f} |")
md.append("| **Alface** | R$ 4,00/maco | **PENDENTE — rendimento (quantos lanches/maco) nao informado** |")
md.append("")
md += tbl("1. Hamburgueres", list(BURGERS), PRICE_IFOOD, PRICE_SITE) + [""]
md += tbl("2. Porcoes", list(PORTIONS), PRICE_IFOOD, PRICE_SITE) + [""]
md += tbl("3. Combos", list(COMBO_COSTS), PRICE_IFOOD, PRICE_SITE) + [""]
md.append("* Custo conhecido = ingredientes quantificados + molho/ketchup + potinhos + embalagem(ens). Sem alface.")
md.append("")
md.append("## 4. Custos operacionais mensais e ponto de equilibrio")
md.append("")
md.append("Fixos informados: aluguel R$ 250 + energia R$ 330 + agua R$ 30 + gas R$ 230 (2 botoes x R$ 115) = **R$ 840,00/mes**. Com 500 pedidos/mes, a media e R$ 1,68/pedido — **media aritmetica, nao custo do item** (a composicao real dos pedidos muda esse valor).")
md.append("")
md.append("Ponto de equilibrio (pedidos/mes) = 840 / margem bruta media por pedido (antes de mao de obra, taxas, alface, desperdicio):")
md.append("")
md.append("| Margem media por pedido (simulacao) | Pedidos p/ cobrir R$ 840 | Resultado a 500 pedidos (so apos o fixo informado) |")
md.append("|---|---|---|")
for m in (10,15,20,25,30):
    md.append(f"| R$ {m:.2f} | {840/m:.0f} | R$ {500*m-840:,.2f} |")
md.append("")
md.append("Leitura: mesmo no cenario modesto (margem media R$ 10/pedido), 500 pedidos cobrem os R$ 840 fixos varias vezes — mas isso **ainda nao e lucro liquido**, porque faltam mao de obra, comissao iFood, taxas de pagamento, alface e desperdicio. O mix real (quantos combos x avulsos, iFood x site) e decisivo e hoje e **desconhecido**.")
md.append("")
md.append("## 5. Pendencias para chegar ao lucro liquido real (nao inventar)")
md.append("")
md.append("- Rendimento do maco de alface; custo do abacaxi (Havaiano/Supremo Abacaxi) e preco de custo da cebola caramelizada extra; custo da Onion Rings (so no site).")
md.append("- Comissao/taxa iFood por pedido e taxa de antecipacao; taxa da maquininha/Pix por canal.")
md.append("- Mao de obra (quantas pessoas, custo/mes), desperdicio/perdas %, combustivel/motoboy por entrega.")
md.append("- Mix de vendas (iFood x site; burgers x combos x avulsos) — via exportacao do iFood ou do painel.")
md.append("- Confirmar: documento 'GK Hamburgueria' = Blaze Burger? E 'Especial' (iFood) = 'Supremo' (site) com 2 carnes?")
md.append("")
md.append("_Arquivos irmaos: `ficha_tecnica.csv` (mesmos numeros, auditavel). Script: `gerar_ficha_tecnica.py`._")

with open(os.path.join(OUT_DIR, "ficha_tecnica.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(md) + "\n")
with open(os.path.join(OUT_DIR, "ficha_tecnica.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print("OK", len(rows), "linhas")
for r in rows: print(r)
print("FIXO_MENSAL 840.00 | MEDIA_500_PEDIDOS", 840/500)
