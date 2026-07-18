import numpy as np
import pandas as pd

np.random.seed(42)
anos = list(range(2015, 2025))
culturas = ["Soja", "Milho", "Café", "Cana-de-açúcar"]
regioes = ["Sudeste", "Sul", "Centro-Oeste", "Nordeste"]

base_producao = {"Soja": 3200, "Milho": 2800, "Café": 450, "Cana-de-açúcar": 6500}
tendencia = {"Soja": 1.06, "Milho": 1.03, "Café": 1.01, "Cana-de-açúcar": 1.02}
fator_regiao = {"Sudeste": 1.0, "Sul": 1.15, "Centro-Oeste": 1.25, "Nordeste": 0.55}

linhas = []
for cultura in culturas:
    for regiao in regioes:
        producao = base_producao[cultura] * fator_regiao[regiao]
        for ano in anos:
            producao *= tendencia[cultura] * np.random.normal(1, 0.05)
            area_plantada = producao / np.random.uniform(2.8, 3.6)
            linhas.append({
                "ano": ano,
                "cultura": cultura,
                "regiao": regiao,
                "producao_mil_toneladas": round(producao, 1),
                "area_plantada_mil_hectares": round(area_plantada, 1),
            })

df = pd.DataFrame(linhas)
df["produtividade_ton_ha"] = round(df["producao_mil_toneladas"] / df["area_plantada_mil_hectares"], 2)
df.to_csv("producao_agricola.csv", index=False)
print(df.shape)
print(df.head())
