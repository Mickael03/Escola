import funcoes

if __name__ == "__main__":

    # Consulta as turmas e disciplinas
    filepath_turmas_disciplinas = "dados/turmas.json"
    id_turmas = funcoes.turmas_disciplinas(filepath_turmas_disciplinas)

    """
    for key, values in id_turmas.items():
        print(f"{key}:")
        for value in values:
            print(f"\t{value}")

    # Consula os nomes do alunos
    filepath_nomes_turma = 'dados/alunos_por_turma/1A.txt'
    nomes_dos_alunos = funcoes.nomes_alunos(filepath_nomes_turma)
    for aluno in nomes_dos_alunos:
        print(aluno)

    # Lista os nomes dos aluno de acordo com a turma
    filepath_nomes_turma = 'dados/alunos_por_turma/'
    for turma in id_turmas.keys():
        nomes_dos_alunos = funcoes.nomes_alunos(filepath_nomes_turma + str(turma) + ".txt")
        print(turma)
        for aluno in nomes_dos_alunos:
            print(f"\t{aluno}")
    """
    
    # Caminho para o arquivo com os nomes dos alunos
    filepath_nomes_turma = 'dados/alunos_por_turma/'

    # Lista os nomes dos alunos para disciplina e turma
    for turma, disciplinas in id_turmas.items():
        nomes_dos_alunos = funcoes.nomes_alunos(filepath_nomes_turma + str(turma) + ".txt")
        for disciplina in disciplinas:
            print(f"{turma}:\n\t{disciplina}:")
            for aluno in nomes_dos_alunos:
                print(f"\t\t{aluno}")