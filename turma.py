class Turma:
    def __init__(self):
        self.turma = []
        self.menorNota = None
        self.maiorNota = None

    def cadastrarAlunos(self, alunos):
        for i in alunos:
            self.turma.append(i)
            if self.menorNota is None or i.nota < self.menorNota.nota:
                self.menorNota = i
            if self.maiorNota is None or i.nota > self.maiorNota.nota:
                self.maiorNota = i

    def mostrarAlunos(self):
        print('Quantidade de alunos:', len(self.turma))
        for x in self.turma:
            print(x.mostrarAluno())
