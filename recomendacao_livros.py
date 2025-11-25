def recomendar_livros():
    nome_entrada = "livros_avaliacao.txt"
    nome_saida = "livros_recomendados.txt"
    
    try:
        with open(nome_entrada, "r", encoding="utf-8") as arquivo_entrada:
            linhas = arquivo_entrada.readlines()
    except FileNotFoundError:
        print(f"ERRO: Arquivo '{nome_entrada}' não encontrado. Execute a avaliação primeiro.")
        return

    lista_filtrada = []

    for linha in linhas:
        linha = linha.strip()
        if not linha:
            continue
            
        partes = [parte.strip() for parte in linha.split(',')]
        
        if len(partes) >= 5:
            nota = float(partes[-1])
            status = partes[-2]
            titulo = ", ".join(partes[1:-3]).strip()
            registro_completo = linha
            if status.upper() in ("LIDO", "LENDO"):
                lista_filtrada.append((nota, titulo, registro_completo))

   
    livros_ordenados = sorted(
        lista_filtrada, 
        key=lambda x: (-x[0], x[1])
    )

    
    top_5 = livros_ordenados[:5] 

    with open(nome_saida, "w", encoding="utf-8") as arquivo_saida:
        for nota, titulo, registro_completo in top_5:
            arquivo_saida.write(f"{registro_completo}\n")

    print(f"✅ Arquivo '{nome_saida}' criado com os {len(top_5)} livros mais bem avaliados (Lidos/Lendo).")

if __name__ == "__main__":
    recomendar_livros()