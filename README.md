# Relatório da Atividade 2 - Avaliação de Desempenho da Soma de Valores em Paralelo

**Disciplina:** Programação Paralela e Distribuída

**Aluno:** Marcos de Oliveira Campos

**Turma:** ADS04N1

**Professor:** Rafael Marconi Ramos

**Data:** 18 de Março de 2026

---

# 1. Descrição do Problema

## Orientações para preenchimento

O programa implementado resolve o problema de somar um grande conjunto de números (10 milhões de valores) comparando o desempenho da versão serial com versões paralelizadas usando threads.

### Detalhamento

* **Problema implementado**: Soma de 10 milhões de números lidos de um arquivo, comparando desempenho serial vs. paralelo
* **Algoritmo utilizado**: Abordagem divide-and-conquer com ThreadPoolExecutor - o arquivo é dividido em chunks, cada thread soma seu chunk, e depois os resultados parciais são somados
* **Tamanho da entrada**: 10.000.000 números (arquivo de ~33 MB)
* **Objetivo da paralelização**: Avaliar se o uso de múltiplas threads melhora o desempenho em operações de leitura e cálculo sobre grandes volumes de dados

### Questões respondidas

* **Objetivo do programa**: Medir e comparar o tempo de execução de uma soma simples usando 1, 2, 4, 8 e 12 threads, calculando Speedup e Eficiência
* **Volume de dados processado**: 10.000.000 números (aproximadamente 80 MB em memória como floats)
* **Algoritmo utilizado**: Soma paralela com particionamento de dados e ThreadPoolExecutor do Python
* **Complexidade aproximada**: O(n) para soma sequencial, onde n é o número de elementos; com paralelização teórica O(n/p) com p threads, porém com overhead de sincronização

---

# 2. Ambiente Experimental

## Informações do Hardware e Software

| Item                        | Descrição |
| --------------------------- | --------- |
| Processador                 | Intel Core i7 (8 núcleos lógicos) |
| Número de núcleos           | 8 |
| Memória RAM                 | 16 GB |
| Sistema Operacional         | Microsoft Windows 11 Pro |
| Linguagem utilizada         | Python 3.13.7 |
| Biblioteca de paralelização | concurrent.futures.ThreadPoolExecutor |
| Compilador / Versão         | Python 3.13.7 |

---

# 3. Metodologia de Testes

## Procedimento experimental

**Medição de tempo**: Utilizado `time.perf_counter()` para medir o tempo de execução de forma precisa em cada execução.

**Número de execuções**: 3 execuções para cada configuração (threads = 1, 2, 4, 8, 12).

**Cálculo da média**: Tempo médio = soma de todos os tempos / número de execuções.

**Tamanho da entrada**: 10.000.000 números inteiros lidos de um arquivo de texto (numero2.txt).

### Configurações testadas

Os experimentos foram realizados nas seguintes configurações:

* 1 thread/processo (versão serial)
* 2 threads/processos
* 4 threads/processos
* 8 threads/processos
* 12 threads/processos

### Metodologia

1. Arquivo com 10 milhões de números é carregado na memória uma única vez
2. Para cada configuração de threads:
   - O programa executa 3 vezes
   - Cada execução divide os dados em chunks iguais (um por thread)
   - Cada thread soma seu chunk usando a função `sum()` nativa do Python
   - Os resultados parciais são somados para obter o total
   - O tempo total de execução é medido (incluindo overhead de thread)
3. Calcula-se a média dos 3 tempos de execução
4. Calcula-se Speedup e Eficiência com base no tempo serial

---

# 4. Resultados Experimentais

Tabela com os **tempos médios de execução** obtidos em segundos:

| Nº Threads/Processos | Tempo de Execução (s) |
| -------------------- | --------------------- |
| 1                    | 0.107902              |
| 2                    | 0.329976              |
| 4                    | 0.250981              |
| 8                    | 0.266487              |
| 12                   | 0.249071              |

---

# 5. Cálculo de Speedup e Eficiência

## Fórmulas Utilizadas

### Speedup

$$\text{Speedup}(p) = \frac{T(1)}{T(p)}$$

Onde:
* **T(1)** = tempo da execução serial = 0.107902 s
* **T(p)** = tempo com p threads/processos

### Eficiência

$$\text{Eficiência}(p) = \frac{\text{Speedup}(p)}{p}$$

Onde:
* **p** = número de threads ou processos

---

# 6. Tabela de Resultados

Resultados consolidados de tempo, Speedup e Eficiência:

| Threads/Processos | Tempo (s) | Speedup | Eficiência |
| ----------------- | --------- | ------- | ---------- |
| 1                 | 0.107902  | 1.0000  | 1.0000     |
| 2                 | 0.329976  | 0.3270  | 0.1635     |
| 4                 | 0.250981  | 0.4299  | 0.1075     |
| 8                 | 0.266487  | 0.4049  | 0.0506     |
| 12                | 0.249071  | 0.4332  | 0.0361     |

---

# 7. Gráfico de Tempo de Execução

Gráfico mostrando o **tempo de execução em função do número de threads/processos**:

![Gráfico Tempo Execução](graficos/tempo_execucao.png)

---

# 8. Gráfico de Speedup

Gráfico mostrando o **speedup obtido** com a linha de speedup ideal (linear) para comparação:

![Gráfico Speedup](graficos/speedup.png)

---

# 9. Gráfico de Eficiência

Gráfico mostrando a **eficiência da paralelização**:

![Gráfico Eficiência](graficos/eficiencia.png)

---

# 10. Análise dos Resultados

## Questões respondidas

### O speedup obtido foi próximo do ideal?

**NÃO**. O speedup obtido foi **muito inferior** ao ideal. Com 2 threads, esperava-se um speedup de ~2.0, mas obteve-se apenas 0.327. Este resultado negativo (pior desempenho com paralelização) é um claro indicador de que o overhead de paralelização superou os benefícios.

### A aplicação apresentou escalabilidade?

**NÃO houve escalabilidade positiva**. Na verdade, o programa ficou **mais lento** com a adição de threads. O tempo aumentou de 0.108s (1 thread) para 0.330s (2 threads), depois diminuiu gradualmente até 0.249s (12 threads), mas ainda mantém-se consideravelmente mais lento que a versão serial.

### Em qual ponto a eficiência começou a cair?

A eficiência caiu **a partir de 2 threads**. A versão serial (1 thread) tem eficiência de 1.0 (100%), enquanto 2 threads apresenta eficiência de apenas 16.35%. A eficiência continua caindo conforme aumenta o número de threads, atingindo 3.61% com 12 threads.

### O número de threads ultrapassa o número de núcleos físicos da máquina?

**SIM**. O sistema tem 8 núcleos lógicos, e testamos até 12 threads. Isso significa que com 12 threads, há overhead de context switching do sistema operacional.

### Houve overhead de paralelização?

**SIM, enorme overhead**. O custo de criar threads, sincronizar, dividir dados e agrupar resultados superou completamente o benefício de processamento paralelo. O programa com 2 threads é **3x mais lento** que a versão serial.

## Análise de causas

### Possíveis motivos para perda de desempenho

1. **GIL (Global Interpreter Lock)**: Python tem o Global Interpreter Lock que impede que múltiplas threads executem bytecode Python simultaneamente. Embora `sum()` seja implementado em C e libere o GIL, o overhead de gerenciamento de threads ainda é significativo.

2. **Overhead de Thread**: Criar e gerenciar threads tem um custo computacional. Para dados pequenos ou operações simples (como soma), esse custo pode superar o benefício do paralelismo.

3. **Contenção de memória**: Múltiplas threads acessando a mesma memória podem causar cache misses e contenção. O algoritmo não tem sincronização de locks, mas o sistema ainda sofre com acesso concorrente à memória.

4. **Scheduling overhead**: Com 12 threads em apenas 8 núcleos, o sistema operacional tem que fazer context switching frequente, adicionar overhead.

5. **Simplicidade da tarefa**: A soma é uma operação extremamente simples (O(n)). O tempo gasto em paralelização supera o tempo economizado em computação paralela.

## Gargalos identificados

- **Sincronização em ThreadPoolExecutor**: O overhead de coordenação entre threads é muito alto
- **Acesso à memória**: Leitura de dados por múltiplas threads pode causar contenção
- **I/O associado**: Se os dados não estiverem totalmente em cache, operações de memória podem ser o gargalo

---

# 11. Conclusão

## Conclusões principais

1. **A paralelização NÃO trouxe ganho de desempenho**. Na verdade, prejudicou significativamente o desempenho, tornando o programa até 3x mais lento.

2. **Melhor número de threads**: A configuração mais rápida (excluindo a serial) foi com 12 threads (0.249s), mas ainda é 2.3x mais lenta que a versão serial (0.108s).

3. **Não há escalabilidade**: O programa não escala bem com o aumento do paralelismo. Há uma leve melhoria de 2 para 12 threads, mas não é suficiente para justificar o uso de paralelização.

4. **Motivo da ineficiência**: Para operações simples em Python (como soma), o GIL e o overhead de thread management são fatores limitantes que superam os benefícios de processamento paralelo.

## Sugestões de melhorias

### Para melhor desempenho com threads:
1. **Usar Cython ou NumPy**: Implementar em C através de Cython ou usar arrays NumPy que operam sem GIL
2. **Usar multiprocessing**: Em vez de threading, usar `multiprocessing.Pool` que cria processos separados, contornando o GIL
3. **Aumentar volume de computação**: Para operações mais complexas (não apenas soma), o paralelismo teria mais tempo para compensar o overhead

### Implementação recomendada:
Para este problema específico, recomenda-se:
- **NumPy**: `numpy.sum()` em array NumPy seria extremamente rápido
- **Multiprocessing**: Se o GIL é o problema, processos paralelos seriam melhores
- **C/C++**: Para máximo desempenho, compilar crítico em C

## Resumo final

A atividade demonstrou um caso clássico onde a paralelização **prejudica** o desempenho. Isto é comum em Python para operações simples em dados que cabem em cache. A lição aprendida é que paralelização não é sempre benéfica e deve ser aplicada estrategicamente, considerando:
- Complexidade da tarefa
- Overhead de paralelização
- Limitações da linguagem (GIL em Python)
- Volume de comunicação vs. computação

---
