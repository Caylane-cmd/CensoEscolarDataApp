
import pandas as pd

# 1. Ler os arquivos CSV do Censo Escolar 2025
escolas = pd.read_csv(
    "Tabela_Escola_2025.csv",
    sep=";",
    encoding="latin1"
)

matriculas = pd.read_csv(
    "Tabela_Matricula_2025.csv",
    sep=";",
    encoding="latin1"
)

# 2. Selecionar os campos das instituições de ensino
colunas_escolas = [
    "NO_ENTIDADE",
    "CO_ENTIDADE",
    "NO_UF",
    "SG_UF",
    "CO_UF",
    "NO_MUNICIPIO",
    "CO_MUNICIPIO",
    "NO_MESORREGIAO",
    "CO_MESORREGIAO",
    "NO_MICRORREGIAO",
    "CO_MICRORREGIAO",
    "NU_ANO_CENSO",
    "NO_REGIAO",
    "CO_REGIAO"
]

# 3. Selecionar os campos de matrículas
colunas_matriculas = [
    "CO_ENTIDADE",
    "QT_MAT_BAS",
    "QT_MAT_INF",
    "QT_MAT_FUND",
    "QT_MAT_MED",
    "QT_MAT_PROF",
    "QT_MAT_EJA",
    "QT_MAT_ESP"
]

escolas = escolas[colunas_escolas]
matriculas = matriculas[colunas_matriculas]

# 4. Juntar os dados usando o código da instituição
dados = pd.merge(
    escolas,
    matriculas,
    on="CO_ENTIDADE"
)

# 5. Filtrar somente as instituições da Paraíba
paraiba = dados[dados["SG_UF"] == "PB"].copy()

# 6. Ordenar pelo total de matrículas, do maior para o menor
paraiba = paraiba.sort_values(
    by="QT_MAT_BAS",
    ascending=False
)

# 7. Deixar os nomes dos campos em letras minúsculas
paraiba.columns = paraiba.columns.str.lower()

# 8. Gerar o arquivo JSON com todas as instituições da Paraíba
paraiba.to_json(
    "instituicoes_paraiba.json",
    orient="records",
    force_ascii=False,
    indent=4
)

# 9. Mostrar o resultado no terminal
print("Total de instituições da Paraíba:", len(paraiba))
print("Arquivo JSON gerado com sucesso!")
print(paraiba.head(10))
