# COPIE E COLE ESTE ENUNCIADO NO TERMINAL EM UM ARQUIVO .py. 
# Para executar no terminal use "python3 nome_arquivo.py"
# Use somente o Classroom e o GitHub. Uso do Google ou qualquer tipo de IA = zero!
# Link GitHub professor: https://github.com/profpatrickoli/1TRI-DesSistemas
# 1) (0,5 p) Crie variáveis para armazenar seu nome, nota da prova escrita, série e turma. Após isso, mostre no terminal uma mensagem personalizada se apresentando.
nome = "Murilo"
nota = 3.0
série = "3º ds"
turma = "c"

print("ola, meu nome é", nome, "tirei", nota, "na prova, sou do", série , turma,)

# 2) (0,5 p) Crie uma lista com 3 atividades que você gosta de fazer no final de semana.

atividades = ["jogar, sair, escrever"]

# 3) (1,0 p) Crie uma condição que verifica se sua nota da prova é maior que a média 1,8.
media = 1.8
if nota >= media:
    print("encontramos o albert epstein!")
else:
    print("encontramos o patrick estrela KKKKKKKKK")

# 4) (1,0 p) Crie uma função mostra no terminal a quantidade de litros de leite que devem ser consumidos diariamente por uma pessoa. Depois execute a função colocando um peso como parâmetro.
peso = 73
def qtd_litros():
    leite = (peso * 0.035)
    print("beba", leite, "litros de raw milk") 
qtd_litros()   


# Para calcular, siga a fórmula: qtd_litros = 0,035 * peso.

# 5) (1,0 p) Crie um código que verifica se "estudar" existe na lista criada da questão 2. Use o laço de repetição que preferir.


# 6) (1,0 p) Crie um laço de repetição que conta de 1 a 128, mas ao invés de somar 1 no contador, multiplique-o por 2.