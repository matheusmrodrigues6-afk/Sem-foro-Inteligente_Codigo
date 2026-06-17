import time #Importei a biblioteca time, assim permitindo que eu utilize o sleep() para criar pausas no programa, como delay, que seria os segundos.

print("SEMÁFORO INTELIGENTE") #Título do programa.

ruas = ["Rua A", "Rua B"] #Lista (vetor) que armazena os nomes das ruas.
veiculos = [] #Lista (vetor) que irá armazenar a quantidade de veículos de cada rua.

veiculos.append(int(input("Quantidade de veículos na Rua A: "))) #Campo para o usuário digitar um número. O valor é convertido para inteiro e armazenado na lista.
veiculos.append(int(input("Quantidade de veículos na Rua B: "))) #Campo para o usuário digitar um número. O valor é convertido para inteiro e armazenado na lista.

if veiculos[0] > veiculos[1]: #Verifica se a quantidade de veículos da Rua A é maior que a da Rua B.
    prioridade = ruas[0] #Se a condição for verdadeira, a Rua A recebe a prioridade.
    fluxo = veiculos[0] #Guarda o fluxo da Rua A na variável fluxo.
else: #É executado quando a Rua A não possui mais veículos que a Rua B.
    prioridade = ruas[1] #Define a Rua B como prioridade no momento.
    fluxo = veiculos[1] #Guarda o fluxo da Rua B na variável fluxo.

tempo_verde = 10 + fluxo #Calcula o tempo do sinal verde, quanto mais veículos houver, maior será o tempo.

print("=== ANÁLISE DO TRÂNSITO ===") #Título.
print("Rua prioritária:", prioridade) #Mostra qual rua recebeu prioridade.
print(f"Fluxo detectado: {fluxo} veículos") #Exibe a quantidade de veículos. O f permite inserir variáveis dentro do texto.
print(f"Tempo do verde: {tempo_verde} segundos") #Mostra o tempo calculado para o sinal verde.

print("\n=== DADOS DAS RUAS ===") #Título para exibir os dados armazenados no vetor.

for i in range(len(ruas)): #Percorre todas as posições da lista.
    print(f"{ruas[i]}: {veiculos[i]} veículos") #Mostra os valores armazenados nos vetores.

print("🚦 INICIANDO CICLO DO SEMÁFORO...") #Exibe uma mensagem informando o início do ciclo.

print("🟢") #Mostra que o sinal está verde.
time.sleep(tempo_verde) #Faz o programa esperar a quantidade de segundos calculada.

print("🟡") #Mostra que o sinal está amarelo.
time.sleep(2) #Faz o programa esperar 2 segundos.

print("🔴") #Mostra que o sinal está vermelho.
time.sleep(3) #Faz o programa esperar 3 segundos.

print("Sistema funcionando normalmente.") #Simula a verificação do sistema.
print("Dados enviados para a nuvem.") #Simula o envio dos dados para um servidor em nuvem.
print("Dashboard atualizado.") #Simula a atualização do painel de monitoramento remoto.


#FLUXOGRAMA DO PROGRAMA:

# Usuário informa veículos
#         ↓
# Dados são armazenados em vetores
#         ↓
# Sistema analisa
#         ↓
# Escolhe a rua prioritária
#         ↓
# Calcula o tempo do verde
#         ↓
# Mostra Verde
#         ↓
# Mostra Amarelo
#         ↓
# Mostra Vermelho
#         ↓
# Envia dados para a nuvem
#         ↓
# Atualiza dashboard