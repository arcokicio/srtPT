import requests
import time

# ================= CONFIGURAÇÕES =================
ARQUIVO_ORIGEM = "CS50X - c"
ARQUIVO_DESTINO = "legenda_ptbr.srt"
URL_API = "http://localhost:11434/api/generate"
MODELO = "translate:latest"

# Dicionário de atalhos: O script traduz isso sozinho sem usar a GPU!
TAGS_AUTOMATICAS = {
    "[Music]": "[Música]",
    "[Applause]": "[Aplausos]",
    "[Laughter]": "[Risadas]",
    "[Silence]": "[Silêncio]"
}
# =================================================

def processar_bloco(bloco_texto):
    linhas = bloco_texto.strip().split("\n")
    
    # Se o bloco estiver quebrado ou incompleto, devolve como está
    if len(linhas) < 3:
        return bloco_texto

    numero = linhas[0]
    timestamp = linhas[1]
    texto_ing = "\n".join(linhas[2:]).strip()

    # 1. FILTRO INTELIGENTE: É só uma tag de som?
    if texto_ing in TAGS_AUTOMATICAS:
        texto_pt = TAGS_AUTOMATICAS[texto_ing]
        return f"{numero}\n{timestamp}\n{texto_pt}"
    
    # 2. SE FOR TEXTO REAL: Manda para a IA na RX 580
    payload = {
        "model": MODELO,
        "prompt": bloco_texto,
        "stream": False
    }
    
    try:
        resposta = requests.post(URL_API, json=payload, timeout=60)
        resposta.raise_for_status()
        return resposta.json().get("response", "").strip()
    except Exception as e:
        print(f"\n[ERRO na IA] {e}")
        return None

def iniciar_traducao():
    print("Lendo as 10 mil linhas...")
    try:
        with open(ARQUIVO_ORIGEM, "r", encoding="utf-8") as f:
            conteudo = f.read()
    except FileNotFoundError:
        print(f"Erro: O arquivo '{ARQUIVO_ORIGEM}' não foi encontrado.")
        return

    blocos = conteudo.strip().split("\n\n")
    total_blocos = len(blocos)
    print(f"Total de blocos detectados: {total_blocos}")
    
    open(ARQUIVO_DESTINO, 'w', encoding="utf-8").close()
    tempo_inicio = time.time()

    for index, bloco in enumerate(blocos, 1):
        print(f"[{index}/{total_blocos}] Processando...", end=" ", flush=True)
        
        texto_final = processar_bloco(bloco)
        
        if texto_final:
            with open(ARQUIVO_DESTINO, "a", encoding="utf-8") as f_out:
                f_out.write(texto_final + "\n\n")
            print("OK")
        else:
            print("FALHA. Mantendo original.")
            with open(ARQUIVO_DESTINO, "a", encoding="utf-8") as f_out:
                f_out.write(bloco + "\n\n")

    tempo_total = (time.time() - tempo_inicio) / 60
    print(f"\n✅ Concluído em {tempo_total:.2f} minutos!")

if __name__ == "__main__":
    iniciar_traducao()