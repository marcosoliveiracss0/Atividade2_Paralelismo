import time
from concurrent.futures import ThreadPoolExecutor


INPUT_FILE = "numero2.txt"
NUM_EXECUCOES = 3
THREAD_COUNTS = [1, 2, 4, 8, 12]  # Configurações a testar


def load_numbers(filename):
    """Carrega números do arquivo"""
    print(f"Carregando números de {filename}...")
    numbers = []
    with open(filename, 'r') as f:
        for line in f:
            try:
                numbers.append(float(line.strip()))
            except ValueError:
                continue
    print(f"Total de números carregados: {len(numbers)}")
    return numbers


def soma_serial(numbers):
    """Solução serial - soma simples dos números"""
    total = sum(numbers)
    return total


def soma_paralela(numbers, num_threads):
    """Solução paralela usando ThreadPoolExecutor"""
    if num_threads == 1:
        return soma_serial(numbers)
    
    
    chunk_size = len(numbers) // num_threads
    chunks = []
    
    for i in range(num_threads):
        start = i * chunk_size
        if i == num_threads - 1:
            # Última chunk recebe todos os restantes
            end = len(numbers)
        else:
            end = start + chunk_size
        chunks.append(numbers[start:end])
    
    
    with ThreadPoolExecutor(max_workers=num_threads) as executor:
        results = list(executor.map(sum, chunks))
    
   
    total = sum(results)
    return total


def medir_tempo_execucao(func, numbers, num_threads=None):
    """Mede o tempo de execução de uma função"""
    start = time.perf_counter()
    
    if num_threads is None:
        resultado = func(numbers)
    else:
        resultado = func(numbers, num_threads)
    
    end = time.perf_counter()
    tempo = end - start
    
    return tempo, resultado


def executar_experimento(numbers):
    """Executa o experimento para todas as configurações"""
    resultados = {}
    
    for num_threads in THREAD_COUNTS:
        print(f"\n{'='*60}")
        print(f"Testando com {num_threads} thread(s)...")
        print(f"{'='*60}")
        
        tempos = []
        
        for execucao in range(NUM_EXECUCOES):
            tempo, resultado = medir_tempo_execucao(soma_paralela, numbers, num_threads)
            tempos.append(tempo)
            print(f"Execução {execucao + 1}: {tempo:.6f}s | Soma: {resultado}")
        
        # Calcular média
        tempo_medio = sum(tempos) / len(tempos)
        print(f"\nTempo médio: {tempo_medio:.6f}s")
        
        resultados[num_threads] = {
            "tempos": tempos,
            "tempo_medio": tempo_medio
        }
    
    return resultados


def calcular_speedup_eficiencia(resultados):
    """Calcula Speedup e Eficiência"""
    tempo_serial = resultados[1]["tempo_medio"]
    
    dados_finais = []
    
    for num_threads in THREAD_COUNTS:
        tempo = resultados[num_threads]["tempo_medio"]
        speedup = tempo_serial / tempo
        eficiencia = speedup / num_threads
        
        dados_finais.append({
            "threads": num_threads,
            "tempo_medio": tempo,
            "speedup": speedup,
            "eficiencia": eficiencia
        })
        
        print(f"Threads: {num_threads:2d} | Tempo: {tempo:.6f}s | "
              f"Speedup: {speedup:.4f} | Eficiência: {eficiencia:.4f}")
    
    return dados_finais


def imprimir_resultados(resultados, dados_finais):
    """Imprime os resultados na tela."""
    
    print("\nTabela de resultados (média de tempos):")
    print("Threads | Tempo (s) | Speedup | Eficiência")
    print("-----------------------------------------")
    for d in dados_finais:
        print(
            f"{d['threads']:>7} | {d['tempo_medio']:>9.6f} | "
            f"{d['speedup']:>7.4f} | {d['eficiencia']:>10.4f}"
        )
    
    print("\nTempos detalhados (por execução):")
    for threads, dados in resultados.items():
        tempos_str = ", ".join(f"{t:.6f}s" for t in dados["tempos"])
        print(f"  {threads:>2} threads: [{tempos_str}]")


def main():
    """Função principal"""
    print("="*60)
    print("AVALIAÇÃO DE DESEMPENHO - SOMA PARALELA")
    print("="*60)
    
    # Carregar dados
    numbers = load_numbers(INPUT_FILE)
    
    print(f"\nNúmero de execuções por configuração: {NUM_EXECUCOES}")
    print(f"Configurações a testar: {THREAD_COUNTS} threads")
    
    # Executar experimento
    print("\nIniciando experimento...")
    resultados = executar_experimento(numbers)
    
    # Calcular métricas
    print(f"\n{'='*60}")
    print("RESULTADOS FINAIS - SPEEDUP E EFICIÊNCIA")
    print(f"{'='*60}\n")
    
    dados_finais = calcular_speedup_eficiencia(resultados)
    
    # Imprimir resultados na tela
    imprimir_resultados(resultados, dados_finais)
    
    print("\n" + "="*60)
    print("Experimento concluído!")
    print("="*60)


if __name__ == "__main__":
    main()
