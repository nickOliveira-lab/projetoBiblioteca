class Aluno: #Classe aluno
    def __init__(self, matricula, nome, turma, cpf, nome_mae, telefone, emprestimos_ativos, total_emprestimos): # Metodo construtos e parâmetros
        self.matricula = matricula
        self.nome = nome
        self.turma = turma
        self.cpf = cpf
        self.nome_mae = nome_mae
        self.telefone = telefone

        self.emprestimos_ativos = emprestimos_ativos
        self.total_emprestimos = total_emprestimos

    def exibir_aluno(self):
        print(f'''
Nome: {self.nome}
Matrícula: {self.matricula}
Turma: {self.turma}
CPF: {self.cpf}
Nome da mãe: {self.nome_mae}
Telefone: {self.telefone}''')

def cadastrar_aluno(): #Cadastrar alunos
    matricula = input("Matrícula: ") #Recebe a matrícula
    while validar_matricula(matricula, alunos) is None: #Verifica se a matricula é válida (Vide metrodo validar_matricula). Se não for irá continuar solicitando até receber um valor válido.
        matricula = input('matricula inválida, digite nova matricula: ')
    
    nome = input("Nome: ").strip()
    while validar_nome(nome) is None: #Verifica se o nome é válido (Vide metrodo validar_nome). Se não for irá continuar solicitando até receber um valor válido.
        nome = input('O campo nome não pode estar em branco. Digite o nome do aluno: ').strip()
    
    turma = input("Turma: ").strip()
    while validar_turma(turma) is None: #Verifica se a turma é válida (Vide metrodo validar_turma). Se não for irá continuar solicitando até receber um valor válido.
        turma = input('O campo turma não pode estar em branco. Digite a turma: ')
    
    cpf = (input('Digite o cpf com 11 digitos: ')).strip()
    while validar_cpf(cpf, alunos) is None:
        cpf = (input('CPF inválido. Digite o cpf com 11 digitos: ')).strip()
    
    nome_mae = input('Digite o nome da mãe: ').strip()
    while nome_mae == '':
         nome_mae = input('O campo não pode estar em branco. Digite o nome da mãe: ').strip()

    telefone = (input('Digite o telefone para contato: ')).strip()
    while telefone == '':
        telefone = (input('Campo não pode estar vazio. Digite o telefone para contato: ')).strip()



    novoAluno = Aluno(matricula, nome, turma, cpf, nome_mae, telefone)
    alunos.append(novoAluno) #Lista 'alunos' recebe as informações e os armazena como um objeto
    
def listar_alunos(): #Lista todos os objetos Aluno registrados na lista alunos
    for aluno in alunos:
        aluno.exibir_aluno()

def buscar_aluno(matricula): #Busca um Aluno com base na matrícula
    for aluno in alunos: # Percorre o atributo matricula na lista alunos
        if aluno.matricula == matricula: #Verifica se a matricula digitada existe
            return aluno #Retorna o objeto Aluno
    return None
    
def validar_matricula(matricula, lista): #Recebe a matricula digitada e a lista alunos
    if matricula == '':# Se a matricula estiver vazia 
        return None # Retorna None (Ja tornando invalido na validação do cadastro)
    for aluno in lista: # Se houver algo, percorre a lista alunos
        if matricula == aluno.matricula: # Verifica se a matricula já consta
            print('Matrícula ja existe')
            return None # Se existir, retorna None (Tornando inválida a validação do cadastro) 
    return matricula # Se for válida irá retornar a matricula para cadastro

def validar_nome(nome):#Recebe o nome digitado
    if  nome == '':# Se estiver vazia 
        return None# Retorna None (Ja tornando invalido na validação do cadastro)
    return nome # Se houver algo retorna o valor para cadastro
    
def validar_turma(turma):# Recebe a turma digitada
    if turma == '':# Se estiver vazia 
        return None# Retorna None (Ja tornando invalido na validação do cadastro)
    return turma # Se houver algo retorna o valor para cadastro

def validar_cpf(cpf, lista):
    if len(cpf) != 11 or not cpf.isdigit():
        return None # Retorna None (Ja tornando invalido na validação do cadastro)
    for aluno in lista: # Se houver algo, percorre a lista alunos
        if cpf == aluno.cpf: # Verifica se o CPF já consta
            print('CPF ja existe')
            return None # Se existir, retorna None (Tornando inválida a validação do cadastro) 
    return cpf # Se for válida irá retornar o CPF para cadastro

def editar_aluno():
    matricula = input('Digite a matrícula do aluno: ')
    aluno = buscar_aluno(matricula)

    if aluno is None:
        print('Aluno não encontrado!')
        

    else:
        print('=====Dados Atuais=====')
        aluno.exibir_aluno()

        novo_nome = input(f'Digite o novo nome (ou enter para manter {aluno.nome}): ').strip()
        if validar_nome(novo_nome) is None:
            pass
        else:
            aluno.nome = novo_nome
        
        nova_turma = input(f'Digite o nova turma (ou enter para manter {aluno.turma}): ').strip()
        if validar_turma(nova_turma) is None:
            pass
        else:
            aluno.turma = nova_turma         

        novo_telefone = input(f'Digite o novo telefor (ou enter para manter {aluno.telefone}): ').strip()
        if novo_telefone == '':
            pass
        else:
            aluno.telefone = novo_telefone

        novo_mae = input(f'Digite o novo nome (ou enter para manter {aluno.nome_mae}): ').strip()
        if novo_mae == '':
            pass
        else:
            aluno.nome_mae = novo_mae     
        
        print('Dados Atualizados com sucesso')
        aluno.exibir_aluno()      

def excluir_aluno(): 
    matricula = input('Digite a matrícula do aluno: ')
    aluno = buscar_aluno(matricula)

    if aluno is None:
        print('Aluno não encontrado!')
    else: 
        
        if aluno.emprestimos_ativos > 0:
            print("Não é possível excluir o aluno. Existem empréstimos ativos.")

        else:
            alunos.remove(aluno)
            print('O aluno foi removido do banco de dados')




alunos = []

cadastrar_aluno()

listar_alunos()
matricula = input('Digite a matricula: ')
buscar_aluno(matricula)

