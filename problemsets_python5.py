# 01. Construindo um dicionário com coisas favoritas
favoritos = {
    "nome": "Lívia",
    "cor": "Azul",
    "livro": "O banquete do cordeiro",
    "atividade": "Natação",
    "animal": "Tartaruga",
    "comida": "Sushi"
}

# 02. Imprimindo o dicionário inteiro e o meu livro favorito
print("Dicionário completo:", favoritos)
print("Livro favorito:", favoritos["livro"])


# 03. Imprimindo o meu livro favorito com variável na chave 
algo_preferido = "livro"
print(favoritos[algo_preferido])

# 04. Imprimindo minha comida favorita de dois jeitos diferentes
comida_preferida = "comida"
print(favoritos[comida_preferida])

print("Comida favorita:", favoritos["comida"])

# 05. Adicionando o meu organismo favorito ao dicionário
algo_preferido = "organism"
favoritos[algo_preferido] = "E. coli"
print(favoritos[algo_preferido])

# 06. Permitindo que o usuário escolha uma chave e veja o seu valor
print("\nEssas são as opções disponíveis: ")
for chave in favoritos:
    print("-", chave)

algo_preferido = input("Digite o nome de uma categoria para saber o valor correspondente: ").lower()

if algo_preferido in favoritos:
    print("O(A) seu/sua", algo_preferido, "favorito(a) é:", favoritos[algo_preferido])
else:
    print("Desculpe, essa opção não existe no dicionário")

# 07. Alterando o valor do meu organismo favorito
favoritos["organismo"] = "A. tumefaciens"
print(favoritos["organismo"])

# 08. Obtenha algo_favorito da linha de comando e um novo valor para essa chave
print("\n---- Atualizando o dicionário ----")
for chave in favoritos:
    print("-", chave)

algo_favorito = input("Digite o nome da chave que deseja alterar:").lower()

if algo_favorito in favoritos:
    novo_valor = input(f"Digite o novo valor para '{algo_favorito}':")
    favoritos[algo_favorito] = novo_valor
    print(f"O valor de '{algo_favorito}' foi alterado para: {novo_valor}")
else:
    print("Atenção! A chave informada não existe no dicionário")

# 09. Imprimindo cada chave e o valor do dicionário correspondente
print("\n--- Dicionário Atualizado ---")
for chave, valor in favoritos.items():
    print(f"- {chave}: {valor}")


# 10. Criando conjuntos de duas fomras e explicando a diferença
print("\n--- Criando Sets ---")

myset = set('ATGTGGG')
print("myset = ", myset)
    # cria um conjunto com cada elemento separado da string
myset2 = {'ATGCCT'}
print("myset2 =", myset2)
    # cria um conjunto com um elemento na string

# 11. Operações entre conjuntos A e B

setA = {3, 14, 15, 9, 26, 5, 35, 9}
setB = {60, 22, 14, 0, 9}

print("\n--- Conuntos definidos ---")
print("Set A:", setA)
print("Set B:", setB)

print("\n--- Operações com Conjuntos ---")
intersecao = setA & setB
print("Interseção:", intersecao)
diferenca = setA - setB
print("Diferença (A - B):", diferenca)
uniao = setA | setB
print("União:", uniao)
dif_simetrica = setA ^ setB
print("Diferença Simétrica:", dif_simetrica)

# 12. Criando um conjunto usando uma sequência de DNA

seqDNA = "GATGGGATTGGGGTTTTCCCCTCCCATGTGCTCAAGACTGGCGCTAAAAGTTTTGAGCTTCTCAAAAGTCTAGAGCCACCGTCCAGGGAGCAGGTAGCTGCTGGGCTCCGGGGACACTTTGCGTTCGGGCTGGGAGCGTGCTTTCCACGACGGTGACACGCTTCCCTGGATTGGCAGCCAGACTGCCTTCCGGGTCACTGCCATGGAGGAGCCGCAGTCAGATCCTAGCGTCGAGCCCCCTCTGAGTCAGGAAACATTTTCAGACCTATGGAAACTACTTCCTGAAAACAACGTTCTGTCCCCCTTGCCGTCCCAAGCAATGGATGATTTGATGCTGTCCCCGGACGATATTGAACAATGGTTCACTGAAGACCCAGGTCCAGATGAAGCTCCCAGAATTCGCCAGAGGCTGCTCCCCCCGTGGCCCCTGCACCAGCAGCTCCTACACCGGCGGCCCCTGCACCAGCCCCCTCCTGGCCCCTGTCATCTTCTGTCCCTTCCCAGAAAACCTACCAGGGCAGCTACGGTTTCCGTCTGGGCTTCTTGCATTCTGGGACAGCCAAGTCTGTGACTTGCACGTACTCCCCTGCCCTCAACAAGATGTTTTGCCAACTGGCCAAGACCTGCCCTGTGCAGCTGTGGGTTGATTCCACACCCCCGCCCGGCACCCGCGTCCGCGCCATGGCCATCTACAAGCAGTCACAGCACATGACGGAGGTTGTGAGGCGCTGCCCCCACCATGAGCGCTGCTCAGATAGCGATGGTCTGGCCCCTCCTCAGCATCTTATCCGAGTGGAAGGAAATTTGCGTGTGGAGTATTTGGATGACAGAAACACTTTTCGTGGGGTTTTCCCCTCCCATGTGCTCAAGACTGGCGCTAAAAGTTTTGAGCTTCTCAAAAGTCTAGAGCCACCGTCCAGGGAGCAGGTAGCTGCTGGGCTCCGGGGACACTTTGCGTTCGGGCTGGGAGCGTGCTTTCCACGACGGTGACACGCTTCCCTGGATTGGCAGCCAGACTGCCTTCCGGGTCACTGCCATGGAGGAGCCGCAGTCAGATCCTAGCGTCGAGCCCCCTCTGAGTCAGGAAACATTTTCAGACCTATGGAAACTACTTCCTGAAAACAACGTTCTGTCCCCCTTGCCGTCCCAAGCAATGGATGATTTGATGCTGTCCCCGGACGATATTGAACAATGGTTCACTGAAGACCCAGGTCCAGATGAAGCTCCCAGAATTCGCCAGAGGCTGCTCCCCCCGTGGCCCCTGCACCAGCAGCTCCTACACCGGCGGCCCCTGCACCAGCCCCCTCCTGGCCCCTGTCATCTTCTGTCCCTTCCCAGAAAACCTACCAGGGCAGCTACGGTTTCCGTCTGGGCTTCTTGCATTCTGGGACAGCCAAGTCTGTGACTTGCACGTACTCCCCTGCCCTCAACAAGATGTTTTGCCAACTGGCCAAGACCTGCCCTGTGCAGCTGTGGGTTGATTCCACACCCCCGCCCGGCACCCGCGTCCGCGCCATGGCCATCTACAAGCAGTCACAGCACATGACGGAGGTTGTGAGGCGCTGCCCCCACCATGAGCGCTGCTCAGATAGCGATGGTCTGGCCCCTCCTCAGCATCTTATCCGAGTGGAAGGAAATTTGCGTGTGGAGTATTTGGATGAC"
set_seq = set(seqDNA)
set_seq2 = {seqDNA}

print("\n--- Criando Sets de Sequências ---")
print("Caracteres únicos encontrados:", set_seq)
print("Quantidade de caracteres únicos:", len(set_seq))
print("Sequência completa:", set_seq2)

# 13. Composição de Nucleotídeos
seqDNA2 = "GAACTCCAAAAATGAAAACATAGTAGCAATCAAAGCATCCCACTATTTTTTGTCTCTCGTTTCATTAGCGTTGTAAATTACTGATACCCTACTATACCTCTACAAGGCCTTTGTCATCTTTTTACTCAAGTGTGAAATCATCACTTATTGTATGAAGGATGAGCTTTCCGTTCGCTAGTTTGCTGAAAAGGCCTTCTGCAATAAGCTCTCTATTATCTTTAAAAAAACCTGGTTCCTGGTCTTCCATTCTGCTAAAAGCTGTAGGGGTTTTATCACGAGATTCCCGTTGGCATTCTGACTTATTAAAAATGCTTACAGAAGAAATGGATTCTTTAAATGGTCAAATTAATACGTGGACAGATAATAATCCTTTATTAGATGAAATTACGAAGCCATACAGAAAATCTTCAACTCGTTTTTTTCATCCGCTTCTTGTACTTCTAATGTCTAGAGCATCAGTAAATGGGGATCCACCGAGTCAGCAACTATTTCAAAGGTACAAACAACTTGCCCGTGTAACAGAATTGATTCATGCTGCCAATATAATTCATATTAATATTGGAGAAGAACAAAGCAACGAACAGATTAAACTTGCAACGTTGGTTGGAGATTATTTACTCGGAAAGGCGTCTGTTGATTTAGCACATTTAGAAAACAACGCTATTACAGAAATTATGGCTTCTGTTATTGCAAACTTAGTTGAAGGGCACTTCGGAAGCCGACAAAATGGCTCTGTTGGTTTGTCAAACGAACGAACCATCCTTCTGCAATCAGCCTTTATGCCAGCAAAGGCATGTTTATGCGCAAGCATATTGAATAACTCATCACAATACATTAATGATGCGTGTTTCAATTATGGAAAATTTCTAGGCTTATCGCTGCAACTGGCCCATAAGCCTGTATCTCCTGACGCCCAAGTTTTGCAAAAGAATAATGACATTTTGAAAACATATGTTGAGAATGCCAAGAGCTCATTGTCTGTTTTCCCCGATATAGAGGCTAAGCAAGCTCTCATGGAAATCGCTAATAGTGTTTCGAAGTAATCGACAGGTATTGTATCCTGGATTAATATTAGGGTGGCTCATGCATGCTCGTGCAATCGTAACAAATATGTCTTTCTTTTACGAATTTTAACGCTTCAATATAAATCATATTTTTCCTCA"
caracteres_unicos = set(seqDNA2)
tamanho_seq = len(seqDNA2)

print("\n--- Verificando a composição de nucleotídeos ---")
print("Caracteres únicos encontrados:", caracteres_unicos)
print("Quantidade de caracteres únicos:", len(set_seq))
print("Quantidade total de nucleotídeos:", tamanho_seq)

    #dicionário de contagem e composição 
nt_comp = {}
for nt in caracteres_unicos:
    nt_comp[nt] = seqDNA2.count(nt)
print("\n--- Composição de nucleotídeos ---")
for nt, count in nt_comp.items():
    print(f"{nt}: {count}")

    #calculando o conteúdo GC
contagem_g = nt_comp.get('G', 0)
contagem_c = nt_comp.get('C', 0)

conteudo_gc = ((contagem_g + contagem_c) / tamanho_seq) * 100
print("\n--- Conteúdo de GC ---")
print(f"Conteúdo de GC: {conteudo_gc:.2f}%")
