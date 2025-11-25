
def criar_arquivo_livros(nome_arquivo="livros.txt"):
    print(f"-> Verificando/Criando o arquivo '{nome_arquivo}'...")
    conteudo = [
        "1997, Harry Potter e a pedra filosofal, J.K ROWLING",
        "1954, A sociedade do anel, J.R.R. TOLKIEN",
        "1960, O sol é para todos, HARPER LEE",
        "2003, o CODIGO DA VINCI, DAN BROWN",
        "1985, IT- a coisa, stephen king",
        "2011, A dança dos dragoes, george r.r martin",
        "2018, minha historia, michellle obama",
        "2005, A menina que roubava livros, Markus zusak",
        "2012, A culpa é das estrelas, John green",
        "2015, A garota no trem, paula hawkins"
    ]
    
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        for linha in conteudo:
            arquivo.write(f"{linha}\n")
    
    print(f"-> Arquivo '{nome_arquivo}' pronto.")

def solicitar_status(titulo):
    opcoes_validas = {"LENDO", "LIDO", "NA FILA"}
    while True:
        status_str = input(f"Status (Lendo/Lido/Na Fila) para '{titulo}': ").strip().upper()
        if status_str in opcoes_validas:
            return status_str.capitalize()
        else:
            print("Status inválido. Use 'Lendo', 'Lido' ou 'Na Fila'.")

def avaliar_livros():
    criar_arquivo_livros()
    
    nome_entrada = "livros.txt"
    nome_saida = "livros_avaliacao.txt"

    try:
        with open(nome_entrada, "r", encoding="utf-8") as arquivo_entrada:
            linhas = arquivo_entrada.readlines()
    except FileNotFoundError:
        print(f"ERRO: Arquivo '{nome_entrada}' não encontrado.")
        return

    livros_avaliados = []
    print("\n--- INÍCIO DA AVALIAÇÃO DE LIVROS ---")
    
    for linha in linhas:
        livro_completo = linha.strip()
        if not livro_completo:
            continue
            
        partes_linha = [parte.strip() for parte in livro_completo.split(',')]
        
        if len(partes_linha) >= 3:
            ano = partes_linha[0]
            autor = partes_linha[-1]
            titulo = ", ".join(partes_linha[1:-1]).strip()
        else:
            ano = "N/A"
            titulo = partes_linha[0] if partes_linha else "N/A"
            autor = "N/A"
            
        status_leitura = solicitar_status(titulo)
        
        while True:
            try:
                nota_str = input(f"Nota (0-10) para '{titulo}' ({autor}): ")
                nota = float(nota_str)
                
                if 0 <= nota <= 10:
                    break
                else:
                    print("Nota inválida! Digite um valor entre 0 e 10.")
            except ValueError:
                print("Entrada inválida! Digite um número.")

        
        nova_linha = f"{ano}, {titulo}, {autor}, {status_leitura}, {nota:.1f}"
        livros_avaliados.append(nova_linha)

    print("--- FIM DA AVALIAÇÃO ---\n")

    with open(nome_saida, "w", encoding="utf-8") as arquivo_saida:
        for item in livros_avaliados:
            arquivo_saida.write(f"{item}\n")

    print(f"✅ Arquivo '{nome_saida}' criado/atualizado com sucesso.")

if __name__ == "__main__":
    avaliar_livros()