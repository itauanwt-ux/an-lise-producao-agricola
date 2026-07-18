import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("producao_agricola.csv")

# 1. Evolução da produção nacional por cultura
plt.figure(figsize=(9,5))
nacional = df.groupby(["ano","cultura"])["producao_mil_toneladas"].sum().reset_index()
for cultura in nacional["cultura"].unique():
    sub = nacional[nacional["cultura"]==cultura]
    plt.plot(sub["ano"], sub["producao_mil_toneladas"], marker="o", label=cultura)
plt.title("Evolução da produção agrícola nacional (2015-2024)")
plt.xlabel("Ano")
plt.ylabel("Produção (mil toneladas)")
plt.legend()
plt.tight_layout()
plt.savefig("evolucao_producao.png", dpi=120)
plt.close()

# 2. Produtividade média por região em 2024
plt.figure(figsize=(8,5))
regiao_2024 = df[df["ano"]==2024].groupby("regiao")["produtividade_ton_ha"].mean().sort_values(ascending=False)
regiao_2024.plot(kind="bar", color="#2c7a4b")
plt.title("Produtividade média por região (2024)")
plt.ylabel("Toneladas/hectare")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("produtividade_regiao.png", dpi=120)
plt.close()

# 3. Participação de cada cultura na produção total de 2024
plt.figure(figsize=(6,6))
share_2024 = df[df["ano"]==2024].groupby("cultura")["producao_mil_toneladas"].sum()
plt.pie(share_2024, labels=share_2024.index, autopct="%1.1f%%", startangle=90)
plt.title("Participação por cultura na produção (2024)")
plt.tight_layout()
plt.savefig("participacao_culturas.png", dpi=120)
plt.close()

# Insights em texto
crescimento = nacional.pivot(index="ano", columns="cultura", values="producao_mil_toneladas")
crescimento_pct = ((crescimento.iloc[-1] / crescimento.iloc[0]) - 1) * 100
print("Crescimento acumulado 2015->2024 (%):")
print(crescimento_pct.round(1))
print("\nRegião mais produtiva em 2024 (produtividade):")
print(regiao_2024)
