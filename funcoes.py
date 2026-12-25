from json import load
from re import search

def turmas_disciplinas(filepath:str)->dict[str, list[str]]:
    """
    Lê um arquivo JSON contendo as turmas e suas disciplinas.
    
    Parâmetros:
        filepath (str): Caminho para o arquivo JSON.

    Retorna:
        dict[str, list[str]] : Chaves são as turmas e os valores são listas com as disciplinas.
    """

    with open(filepath, "r", encoding="utf-8") as file:
        turmas = load(file)

    return turmas

def tratar_nomes(nomes:list[str])->list[str]:
    """
    Trata o nome dos alunos.

    Parâmetro:
        nome(list): Lista de string com os nomes dos alunos, sem tratamento.

    Retorna:
        list[str]: Lista com os nomes dos alunos tratado.
    """

    # Conectores que irão ficar minúsculos
    conectores = {"da", "de", "dos", "das", "do"}

    # Tratamento dos nomes
    for i in range(len(nomes)):
        nome = nomes[i].title().split()
        nome = [p.lower() if p.lower() in conectores else p for p in nome]
        nome_novo = " ".join(nome)
        nomes[i] = nome_novo

    return nomes

def nomes_alunos(filepath:str)->list[str]:
    """
    Lê um arquivo .txt com o nome dos alunos na turma.
    
    Parâmetro:
        filepath (str): Caminho para o arquivo txt.
        
    Retorna:
        list[str] : Lista com os nomes dos alunos.
    """
    with open(filepath, "r", encoding="utf-8") as file:
        nomes = [aluno.strip() for aluno in file]

    return tratar_nomes(nomes)

def main_tex(filepath:str)->list[str]:
    """
    Lê arquivo TEX com o prêambulo do latex.
    
    Preâmbulo:
        filepath (str): Caminho do arquivo latex.
        
    Retorna:
        list[str]: Lista com as linha do código latex.
    """

    
def main(filepath:str)->list[str]:
    """
    Lê um arquivo .tex que contém o preâmbulo dos documentos.
    
    Parâmetro:
        filepath (str): Caminho do documento
        
    Retorna:
        list[str]: Lista com as linhas do arquivo .tex
    """

    # Ler o arquivo .tex
    with open(filepath, "r", encoding="utf-8") as file:
        linhas = file.readlines()

    # identica o preâmbulo do documento (todas as linhas antes de \begin{document})
    for i in range(len(linhas)):
        if re.search(r"\\begin\{document\}", linha[i]):
            preambulo = linha[:i+1]
            break
    
    return preambulo
    