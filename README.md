# Mission Control AI

Entrega da Global Solution 2026.1 (Space Connect) para a disciplina de Pensamento Computacional e Automação com Python.

O programa simula o monitoramento de uma missão espacial experimental. Ele analisa os dados de cada ciclo da missão, gera alertas com uma mensagem descritiva, calcula o risco, identifica a tendência e a área mais afetada, e mostra um relatório final no terminal com uma conclusão.

## Equipe

Missão: Artemis II
Equipe: Equipe Zeus

- Matheus Borges Soares - RM 574085
- Murilo Henrique Souza Ignacio - RM 573621
- Ryan Luther Roque - RM 572993

## Como executar

```
python mission_control.py
```

Não precisa instalar nada, só Python 3.

## Como funciona

Os dados ficam na matriz `dados_missao`. Cada linha é um ciclo da missão e as colunas seguem a ordem: temperatura, comunicação, bateria, oxigênio e estabilidade. Criamos 7 ciclos que simulam uma missão que começa estável, entra em colapso no ciclo 5 e depois se recupera parcialmente.

Para cada métrica, o sistema mostra o valor, o status (NORMAL, ATENÇÃO ou CRÍTICO) e uma mensagem descritiva.

## Regras de alerta

Usamos os limites sugeridos no enunciado da atividade:

| Métrica | NORMAL | ATENÇÃO | CRÍTICO |
|---------|--------|---------|---------|
| Temperatura | 18 a 30 °C | menor que 18 ou de 31 a 35 °C | maior que 35 °C |
| Comunicação | 60% ou mais | 30 a 59% | menor que 30% |
| Bateria | 50% ou mais | 20 a 49% | menor que 20% |
| Oxigênio | 90% ou mais | 80 a 89% | menor que 80% |
| Estabilidade | 70% ou mais | 40 a 69% | menor que 40% |

Cada classificação gera pontos (NORMAL = 0, ATENÇÃO = 1, CRÍTICO = 2). A soma do ciclo vai de 0 a 10:

- 0 a 2: MISSÃO ESTÁVEL
- 3 a 5: MISSÃO EM ATENÇÃO
- 6 a 10: MISSÃO CRÍTICA

A tendência compara o risco do primeiro ciclo com o do último. A área mais afetada é a que acumulou mais pontos de risco somando todos os ciclos. No fim, o programa imprime uma conclusão automática de acordo com o resultado da missão.

## Funções do programa

- `analisar_temperatura`, `analisar_comunicacao`, `analisar_bateria`, `analisar_oxigenio`, `analisar_estabilidade`: classificam cada métrica
- `classificar_ciclo`: junta o status das 5 métricas de um ciclo
- `mensagem`: devolve a mensagem descritiva de cada métrica
- `calcular_risco`: soma a pontuação do ciclo
- `classificacao_do_ciclo`: define se o ciclo está estável, em atenção ou crítico
- `gerar_recomendacao`: escolhe a recomendação do ciclo
- `analisar_tendencia`: compara o primeiro e o último ciclo
- `area_mais_afetada`: soma os pontos de cada área
- `gerar_relatorio_final`: imprime tudo no terminal

## Evidência de execução

A saída completa do programa está no arquivo `evidencia_execucao.txt`.
