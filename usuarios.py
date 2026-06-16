class Aluno: #Classe aluno
    def __init__(self, matricula, nome, turma): # Metodo construtos e parâmetros
        self.matricula = matricula
        self.nome = nome
        self.turma = turma

def cadastrar_aluno(): #Cadastrar alunos
    matricula = input("Matrícula: ") #Recebe a matrícula
    while validar_matricula(matricula, alunos) == None: #Verifica se a matricula é válida (Vide metrodo validar_matricula). Se não for irá continuar solicitando até receber um valor válido.
        matricula = input('matricula inválida, digite nova matricula: ')
    

    nome = input("Nome: ").strip()
    while validar_nome(nome) == None: #Verifica se o nome é válido (Vide metrodo validar_nome). Se não for irá continuar solicitando até receber um valor válido.
        nome = input('O campo nome não pode estar em branco. Digite o nome do aluno: ').strip()
    
    turma = input("Turma: ").strip()
    while validar_turma(turma) == None: #Verifica se a turma é válida (Vide metrodo validar_turma). Se não for irá continuar solicitando até receber um valor válido.
        turma = input('O campo turma não pode estar em branco. Digite a turma: ').strip()

    novoAluno = Aluno(matricula, nome, turma)
    alunos.append(novoAluno) #Lista 'alunos' recebe as informações e os armazena como um objeto
    
def listar_alunos(): #Lista todos os objetos Aluno registrados na lista alunos
    for aluno in alunos:
        print(f'Nome: {aluno.nome} | Turma: {aluno.turma} | Matricula: {aluno.matricula}')

def buscar_aluno(matricula): #Busca um Aluno com base na matrícula
    for aluno in alunos: # Percorre o atributo matricula na lista alunos
        if aluno.matricula == matricula: #Verifica se a matricula digitada existe
            return aluno #Retorna o objeto Aluno
    return None

def validar_matricula(matricula, alunos): #Recebe a matricula digitada e a lista alunos
    if matricula == '':# Se a matricula estiver vazia 
        return None # Retorna None (Ja tornando invalido na validação do cadastro)
    for aluno in alunos: # Se houver algo, percorre a lista alunos
        if matricula == aluno.matricula: # Verifica se a matricula já consta
            print('Matrícula ja existe')
            return None # Se existir, retorna None (Tornando inválida a validação do cadastro) 
    return matricula # Se for válida irá retornar a matricula para cadastro

def validar_nome(nome):#Recebe o nome digitado
    if  nome == '':# Se estiver vazia 
        return # Retorna None (Ja tornando invalido na validação do cadastro)
    return nome # Se houver algo retorna o valor para cadastro
    
def validar_turma(turma):# Recebe a turma digitada
    if turma == '':# Se estiver vazia 
        return # Retorna None (Ja tornando invalido na validação do cadastro)
    return turma # Se houver algo retorna o valor para cadastro




alunos = []

cadastrar_aluno()
cadastrar_aluno()

matricula = input('Digite a matricula para busca: ')

aluno = buscar_aluno(matricula)
if aluno is not None:
    print(f'Nome: {aluno.nome} | Turma: {aluno.turma} | Matricula: {aluno.matricula}')
else:
    print('Aluno não encontrado')

listar_alunos()

