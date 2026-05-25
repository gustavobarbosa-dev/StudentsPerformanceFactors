import plotly.express as px

def carregar_dados(nome_arquivo):
    dados = []
    try:
        arquivo = open(nome_arquivo, 'r', encoding='utf-8')
        linhas = arquivo.readlines()
        arquivo.close()
        cabecalho = linhas[0].strip().split(',')
        idx_nota = cabecalho.index('Exam_Score')
        idx_tutoria = cabecalho.index('Tutoring_Sessions')
        idx_horas = cabecalho.index('Hours_Studied')
        idx_escolaridade = cabecalho.index('Parental_Education_Level')
        idx_internet = cabecalho.index('Internet_Access')
        idx_extra = cabecalho.index('Extracurricular_Activities')
        for i in range(1, len(linhas)):
            linha_atual = linhas[i].strip().split(',')
            if len(linha_atual) == len(cabecalho):
                aluno = {}
                aluno['ID_Aluno'] = i
                aluno['Exam_Score'] = float(linha_atual[idx_nota])
                aluno['Tutoring_Sessions'] = int(linha_atual[idx_tutoria])
                aluno['Hours_Studied'] = float(linha_atual[idx_horas])
                aluno['Parental_Education_Level'] = linha_atual[idx_escolaridade]
                aluno['Internet_Access'] = linha_atual[idx_internet]
                aluno['Extracurricular_Activities'] = linha_atual[idx_extra]
                dados.append(aluno)
        print(f"Dataset carregado com sucesso! {len(dados)} registros encontrados.\n")
    except Exception:
        print("Erro ao carregar o arquivo. Verifique o nome.")
    return dados

def agrupar_por_escolaridade(dados):
    print("\n--- Agrupamento por Nível de Escolaridade ---")
    grupos = {}
    for aluno in dados:
        escolaridade = aluno['Parental_Education_Level']
        if escolaridade == '':
            escolaridade = 'Nao Informado'
        if escolaridade not in grupos:
            grupos[escolaridade] = []
        grupos[escolaridade].append(aluno['Exam_Score'])
    chaves = list(grupos.keys())
    chaves.sort()
    for escolaridade in chaves:
        notas = grupos[escolaridade]
        soma = 0
        for nota in notas:
            soma = soma + nota
        media = soma / len(notas)
        print(f"-> {escolaridade}: Média = {media:.2f} (Total: {len(notas)} alunos)")

def ordenar_top10_alunos(dados):
    print("\n--- Top 10 Alunos (Maiores Notas) ---")
    copia_dados = list(dados)
    for i in range(10):
        if i >= len(copia_dados):
            break
        pos_maior = i
        for j in range(i + 1, len(copia_dados)):
            if copia_dados[j]['Exam_Score'] > copia_dados[pos_maior]['Exam_Score']:
                pos_maior = j
        aux = copia_dados[i]
        copia_dados[i] = copia_dados[pos_maior]
        copia_dados[pos_maior] = aux
        aluno = copia_dados[i]
        print(f"{i+1}º Lugar - ID: {aluno['ID_Aluno']} | Nota: {aluno['Exam_Score']}")

def comparar_acesso_internet(dados):
    print("\n--- Comparação: Acesso à Internet vs Desempenho ---")
    soma_com = 0
    qtd_com = 0
    soma_sem = 0
    qtd_sem = 0
    for aluno in dados:
        acesso = aluno['Internet_Access'].strip().lower()
        if acesso == 'yes':
            soma_com += aluno['Exam_Score']
            qtd_com += 1
        elif acesso == 'no':
            soma_sem += aluno['Exam_Score']
            qtd_sem += 1
    media_com = soma_com / qtd_com if qtd_com > 0 else 0
    media_sem = soma_sem / qtd_sem if qtd_sem > 0 else 0
    print(f"Média COM acesso à internet: {media_com:.2f} (Total: {qtd_com})")
    print(f"Média SEM acesso à internet: {media_sem:.2f} (Total: {qtd_sem})")

def operacao_conjuntos_extracurricular_tutoria(dados):
    print("\n--- Operação de Conjuntos (Intersecção) ---")
    set_extra = set()
    set_tutoria = set()
    for aluno in dados:
        if aluno['Extracurricular_Activities'].strip().lower() == 'yes':
            set_extra.add(aluno['ID_Aluno'])
        if aluno['Tutoring_Sessions'] > 0:
            set_tutoria.add(aluno['ID_Aluno'])
    interseccao = set_extra.intersection(set_tutoria)
    print(f"Alunos em Atividades Extracurriculares: {len(set_extra)}")
    print(f"Alunos que possuem Tutoria: {len(set_tutoria)}")
    print(f"Alunos que fazem AMBOS (Intersecção): {len(interseccao)}")

def gerar_grafico_barras(dados):
    soma_com = 0
    qtd_com = 0
    soma_sem = 0
    qtd_sem = 0
    for aluno in dados:
        acesso = aluno['Internet_Access'].strip().lower()
        if acesso == 'yes':
            soma_com += aluno['Exam_Score']
            qtd_com += 1
        elif acesso == 'no':
            soma_sem += aluno['Exam_Score']
            qtd_sem += 1

    media_com = soma_com / qtd_com if qtd_com > 0 else 0
    media_sem = soma_sem / qtd_sem if qtd_sem > 0 else 0

    resultado = {
        'Com Internet': media_com,
        'Sem Internet': media_sem
    }
    fig = px.bar(
        x=list(resultado.keys()),
        y=list(resultado.values()),
        title="Média de Notas por Acesso à Internet"
    )
    fig.show()

def gerar_grafico_dispersao(dados):
    fig = px.scatter(
        dados,
        x="Hours_Studied",
        y="Exam_Score",
        title="Relação entre Horas de Estudo e Notas"
    )
    fig.show()

def exibir_menu():
    print("\n" + "="*50)
    print(" SISTEMA DE ANALISE - STUDENT PERFORMANCE FACTORS")
    print("="*50)
    print("1. Agrupar dados por Nível de Escolaridade")
    print("2. Listar Top 10 Alunos (Maiores Notas)")
    print("3. Comparar Notas (Com e Sem Internet)")
    print("4. Analisar Intersecção (Extracurricular e Tutoria)")
    print("5. Gerar Gráfico de Barras")
    print("6. Gerar Gráfico de Dispersão")
    print("0. Sair")
    print("="*50)

def principal():
    nome_arquivo = 'StudentPerformanceFactors.csv'
    dados = carregar_dados(nome_arquivo)
    if len(dados) == 0:
        return

    opcao = ""
    while opcao != "0":
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            agrupar_por_escolaridade(dados)
        elif opcao == '2':
            ordenar_top10_alunos(dados)
        elif opcao == '3':
            comparar_acesso_internet(dados)
        elif opcao == '4':
            operacao_conjuntos_extracurricular_tutoria(dados)
        elif opcao == '5':
            gerar_grafico_barras(dados)
        elif opcao == '6':
            gerar_grafico_dispersao(dados)
        elif opcao == '0':
            print("\nPrograma encerrado.")
        else:
            print("\nOpção inválida.")

if __name__ == "__main__":
    principal()
