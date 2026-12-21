# Dashboard de testes por frente

Gera `index.html` a partir da planilha de casos de teste. Precisa só de Python 3 (sem pacotes extras).

    python3 build.py ../Casos_de_Teste_Regressivo_Protheus_por_Frente_v4.xlsx

Abra `index.html` no navegador. Rode o comando de novo sempre que a planilha mudar.

## Colunas lidas em cada aba de frente
| Coluna | Uso |
|---|---|
| Status (P) | Passou, Falhou, Bloqueado, Em andamento, Não executado |
| Evidência / Defeito (Q) | Chave do defeito (ex.: MERP-1234). Preenchida = caso gerou bug |
| Prioridade, Regressivo, Etapa v4, Horas estimadas | Composição do plano |

## Colunas novas (cabeçalho exato, qualquer posição)
| Cabeçalho | Uso |
|---|---|
| Data execução | Base da evolução semanal |
| Severidade | Crítica, Alta, Média, Baixa |
| Situação do defeito | Aberto, Em correção, Corrigido |
