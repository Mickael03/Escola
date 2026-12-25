import unittest
import funcoes

class LeituraArquivos(unittest.TestCase):
    """
    Testes paras funções: turmas_disciplinas e nomes_alunos
    """
    
    def setUp(self):
        self.arquivo_alunos = 'testes/nomes_alunos.txt'
        self.arquivo_turmas = 'testes/turmas.json'

    def test_nomes_alunos(self):
        # Nomes dos alunos

        resultado = funcoes.nomes_alunos(self.arquivo_alunos)
        esperado = ["Darth Vader", "Ellen Ripley", "RoboCop", "Spock", "O Exterminador (T-800)"]
        self.assertEqual(resultado, esperado)

    def test_turmas_disciplinas(self):
        # Turma e disciplinas

        resultado = funcoes.turmas_disciplinas(self.arquivo_turmas)
        esperado = {"1A": ["Física"],
                    "1B": ["Português"],
                    "1C": ["Física"],
                    "1D": ["Física"],
                    "2A": ["Português"],
                    "2B": ["Física", "Ciências da Natureza e suas Tecnologias", "Matemática"],
                    "2C": ["Física", "Matemática e suas tecnologias"],
                    "3A": ["História"],
                    "3B": ["História"],
                    "3C": ["Física"]
                    }

        self.assertEqual(resultado, esperado)

    # Arquivos inexistentes (Caminho fornecido errado)
    def test_nomes_alunos_arquivo_inexistente(self):
        with self.assertRaises(FileNotFoundError):
            funcoes.nomes_alunos('arquivo_inexistente.txt')

    def test_turmas_disciplinas_json_invalido(self):
        with self.assertRaises(Exception):
            funcoes.turmas_disciplinas('testes/invalido.json')