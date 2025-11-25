def mostrar_top_livros():
    nome_entrada = "livros_recomendados.txt" 
    
    try:
        with open(nome_entrada, "r", encoding="utf-8") as arquivo_entrada:
            linhas = arquivo_entrada.readlines()
    except FileNotFoundError:
        print(f"ERRO: Arquivo '{nome_entrada}' não encontrado. Execute 'recomendacao_livros.py' primeiro.")
        return

    lista_para_print = []

    for linha in linhas:
        linha = linha.strip()
        if not linha:
            continue
        
        partes = [parte.strip() for parte in linha.split(',')]
        
        if len(partes) >= 5:
            ano = partes[0]
            nota = float(partes[-1]) 
            status = partes[-2]
            autor = partes[-3]
            titulo = ", ".join(partes[1:-3]).strip() 
            
            lista_para_print.append((nota, titulo, ano, autor, status))
            
    livros_ordenados_print = sorted(
        lista_para_print, 
        key=lambda x: x[0], 
        reverse=True 
    )

    print("\n==============================================")
    print(" RANKING FINAL (TOP LIVROS RECOMENDADOS) ")
    print("==============================================")
    
    if not livros_ordenados_print:
        print("Nenhum livro para mostrar no ranking.")
        
    for i, (nota, titulo, ano, autor, status) in enumerate(livros_ordenados_print, 1):
        print(f"#{i}. ({ano}) {titulo} - Autor: {autor}")
        print(f"   -> STATUS: {status} | NOTA: {nota:.1f}")
        
    print("==============================================")

if __name__ == "__main__":
    mostrar_top_livros()