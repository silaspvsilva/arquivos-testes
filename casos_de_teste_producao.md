# Casos de teste a partir dos incidentes recorrentes em PRD (Petz / Cobasi)

**Fonte:** `arvore_rastreabilidade 3 (2).html` (repositório `silaspvsilva/arquivos-testes`), gerado em 27/11/2026 a partir do Jira (Squad | e-SysOps).

## Critério de priorização
A página ordena os incidentes ainda não concluídos pela **quantidade de sub-itens criados nos últimos 6 meses (a partir de 26/05/2026)**, porque isso mostra onde o problema continua se repetindo. Mantive esse critério.

| Prioridade | Quem entra | Regra |
|---|---|---|
| **P1 – Crítica** | Posições 1 a 5 do Top 10 | 220 a 491 sub-itens em 6 meses, todos com prioridade Jira High |
| **P2 – Alta** | Posições 6 a 10 do Top 10 | 137 a 205 sub-itens em 6 meses |
| **P3 – Média** | Posições 11 a 20 (mesmo critério, calculado a partir da árvore) | 32 a 124 sub-itens em 6 meses |

Dentro de cada incidente, os casos estão em ordem decrescente de frequência do tema nos sub-itens. O caso mais frequente é o primeiro e recebe a prioridade do incidente. Os demais podem ter prioridade menor.

Os casos foram derivados dos títulos dos sub-itens e das tarefas "[Causa Raiz]" da árvore. Os resultados esperados são inferências minhas e precisam ser validados com o time de negócio.

---

## Ranking

| # | Incidente | Tema | Status Jira | Sub-itens 6m | Total | Prio |
|---|---|---|---|---|---|---|
| 1 | PC-2235 | Ressarcimentos Pix | On Hold | 491 | 1227 | P1 |
| 2 | FID-4519 | Tier Clubz | In Progress | 282 | 304 | P1 |
| 3 | LG-5654 | Ajuste de status / previsão de entrega | On Hold | 266 | 1369 | P1 |
| 4 | SEP-7555 | Integração de pedidos (sacola e pagamento) | In Progress | 259 | 531 | P1 |
| 5 | FID-4607 | Compre e Ganhe: progresso | In Progress | 220 | 395 | P1 |
| 6 | ZEEWEB-580 | Anti-fraude | To Do | 205 | 359 | P2 |
| 7 | PRC-824 | Parceiros: cadastro com falha | To Do | 161* | 228 | P2 |
| 8 | ZEEWEB-601 | Pedidos Storefront/Warehouse Zee | To Do | 147 | 407 | P2 |
| 9 | ZEEWEB-600 | Pagamentos Zee | On Hold | 141 | 282 | P2 |
| 10 | ELITE-1813 | Alarmes: média de vendas acima do esperado | In Progress | 137 | 236 | P2 |
| 11 | FID-4369 | Cashpetz | On Hold | 124 | 352 | P3 |
| 12 | PRC-273 | Parceiros: cupom/comissão | In Progress | 69 | 185 | P3 |
| 13 | ZEEWEB-604 | Zee Portal | To Do | 69 | 91 | P3 |
| 14 | ZEEWEB-568 | Zee: Ressarcimentos Pix | In Progress | 52 | 499 | P3 |
| 15 | ZEEWEB-1032 | Zee B2B Prático | To Do | 50 | 51 | P3 |
| 16 | POCTJ-281 | Vinculação do plano | To Do | 44 | 44 | P3 |
| 17 | ERP-132 | Integração de pedidos no Protheus | In Progress | 42 | 137 | P3 |
| 18 | LG-5346 | Integração com transportadora (Lets/Uber/Magalu) | On Hold | 35 | 87 | P3 |
| 19 | SRV-19955 | Adote | To Do | 32 | 99 | P3 |
| 20 | POCTJ-282 | Moura | To Do | 32 | 32 | P3 |

\* A página mostra 161 para o PRC-824. Recalculando pela árvore, dá 186. A diferença provavelmente vem de itens vinculados. A posição no ranking não muda.

---

## P1 – Crítica

### 1. PC-2235 · Ressarcimentos Pix
Tema dominante: 1175 de 1227 sub-itens têm o título "ressarcimento pix". Causas raiz: ESYSOPS-36867, ESYSOPS-42274.

| ID | Cenário | Passos | Resultado esperado | Prio |
|---|---|---|---|---|
| CT-PIX-01 | Ressarcimento Pix de pedido cancelado e pago | Pagar pedido via Pix, cancelar, aprovar o ressarcimento | Estorno gerado uma vez, valor integral, status do pedido e do ressarcimento consistentes entre site, Protheus e financeiro | P1 |
| CT-PIX-02 | Ressarcimento em pedido de **reenvio** | Gerar reenvio, cancelar o pedido de reenvio, solicitar ressarcimento | O fluxo no Protheus conclui sem falha (ESYSOPS-36867) | P1 |
| CT-PIX-03 | Ressarcimento integral e parcial | Ressarcir item parcial e depois o total do pedido | Soma dos ressarcimentos não ultrapassa o valor pago | P1 |
| CT-PIX-04 | Aprovação de ressarcimento com erro | Aprovar ressarcimento com dado inválido (chave Pix ausente) | Mensagem clara, ressarcimento fica pendente sem duplicar | P1 |
| CT-PIX-05 | Pedido Pix pendente de integração | Pagar Pix e forçar atraso de integração | O pedido integra no Protheus ou é reprocessado, sem ressarcimento indevido | P2 |
| CT-PIX-06 | Pedido cancelado sem fluxo no Protheus | Cancelar pedido pago e conferir o Protheus | Fluxo de cancelamento e ressarcimento criado | P2 |
| CT-PIX-07 | Ressarcimento Zeenow e comprovante | Ressarcir pedido Zeenow e consultar o comprovante | Ressarcimento concluído e comprovante disponível | P2 |

### 2. FID-4519 · Tier Clubz
187 sub-itens "Clubz divergente", 25 "Clubz Prime". Causas raiz: ESYSOPS-40272, ESYSOPS-39402, ESYSOPS-35446, ESYSOPS-36424.

| ID | Cenário | Passos | Resultado esperado | Prio |
|---|---|---|---|---|
| CT-CLB-01 | Tier calculado igual em todos os canais | Cliente com compras em limiar de tier, comparar app, site e backoffice | O mesmo tier em todos os canais | P1 |
| CT-CLB-02 | Contratação do Clubz Prime | Contratar o plano, pagar, conferir status | Status ativo, e não "pendente na Yuno" (ESYSOPS-39402) | P1 |
| CT-CLB-03 | Benefício/desconto do tier aplicado | Comprar com cliente de cada tier | Desconto aplicado em todos os itens elegíveis | P1 |
| CT-CLB-04 | Atualização de tier após compra | Efetivar compra que muda o tier | O tier muda no prazo definido e os benefícios são atualizados | P2 |
| CT-CLB-05 | Renovação do Clubz | Renovar no vencimento | Renovação concluída, sem cobrança duplicada | P2 |
| CT-CLB-06 | Cancelamento (incluindo Prime Prata) e cancelamento de renovação | Cancelar assinatura e renovação | Benefícios revogados na data correta, sem nova cobrança | P2 |

### 3. LG-5654 · Ajuste de status / data de previsão de entrega
1084 sub-itens "ajuste de status", 88 "ajustar status", 26 "ajuste de prazo". Causas raiz: ESYSOPS-33836, ESYSOPS-33841, ESYSOPS-33859, ESYSOPS-37147, ESYSOPS-40916. Bugs ligados: LG-5855, LG-5762, LG-5959, TMS-1277.

| ID | Cenário | Passos | Resultado esperado | Prio |
|---|---|---|---|---|
| CT-STS-01 | Status "Entregue" refletido (Correios) | Pedido entregue pela transportadora, aguardar o evento | O status vira "Entregue" no site, app e Protheus (LG-5855, LG-5762) | P1 |
| CT-STS-02 | Status entregue por Eu Entrego | Entrega confirmada pela Eu Entrego | O status aparece no Protheus (ESYSOPS-40916) | P1 |
| CT-STS-03 | Pedidos Zee em aberto | Pedido Zee entregue, rodar a rotina de atualização | O pedido não permanece em aberto (LG-5959, ESYSOPS-33859) | P1 |
| CT-STS-04 | Atualização da data de previsão de entrega | Alterar prazo de CD ou transportadora | A nova data e hora aparece no pedido e no Manager (ESYSOPS-33841) | P1 |
| CT-STS-05 | Eventos duplicados de tracking | Enviar o mesmo evento de tracking duas vezes | Sem status regredido nem duplicado (ESYSOPS-37147) | P2 |
| CT-STS-06 | Equalização de pedidos do CD | Rodar a rotina de equalização | Status consistentes entre CD, Protheus e site (TMS-1277) | P2 |

### 4. SEP-7555 · Integração de pedidos (sacola e pagamento)
Temas: erro de integração, quebra de link no Manager, pedido pendente/sem integração, status carrinho. Causas raiz: ESYSOPS-33850 (pedido split), ESYSOPS-33858.

| ID | Cenário | Passos | Resultado esperado | Prio |
|---|---|---|---|---|
| CT-INT-01 | Pedido pago integra ao Protheus | Finalizar e pagar um pedido | O pedido chega ao Protheus com status correto, sem permanecer em "Carrinho", "Novo" ou "Pendente" (ESYSOPS-33858) | P1 |
| CT-INT-02 | Pedido split | Comprar itens de origens diferentes | Os pedidos filhos integram e o status do pai é consistente (ESYSOPS-33850) | P1 |
| CT-INT-03 | Pedido NuPay | Pagar com NuPay | Integração concluída e sem pendência | P1 |
| CT-INT-04 | Reenvio de pedido em status carrinho | Reenviar pedido preso | O pedido integra uma única vez | P2 |
| CT-INT-05 | Cupom na sacola | Aplicar cupom e finalizar | Sem erro, desconto correto na integração | P2 |
| CT-INT-06 | "Quebra de link" no Manager | Abrir pedido com divergência de vínculo | O Manager exibe o vínculo correto e permite a correção | P2 |

### 5. FID-4607 · Compre e Ganhe: contabilização de progresso
369 de 395 sub-itens são "Compre e Ganhe". Causa raiz: ESYSOPS-38545.

| ID | Cenário | Passos | Resultado esperado | Prio |
|---|---|---|---|---|
| CT-CEG-01 | Compra elegível soma progresso | Comprar produto do desafio | O progresso aumenta na compra e o valor aparece na carteira | P1 |
| CT-CEG-02 | Meta atingida gera recompensa | Completar o desafio | A recompensa (Cashpetz ou cupom) é creditada uma vez | P1 |
| CT-CEG-03 | Tier Ouro | Compra de cliente nível Ouro | Progresso e bônus corretos para o tier | P2 |
| CT-CEG-04 | Cancelamento ou devolução | Cancelar compra que contou progresso | O progresso é estornado | P2 |
| CT-CEG-05 | Consulta de progresso | Consultar no app e no backoffice | Os valores são iguais nos dois | P3 |

---

## P2 – Alta

### 6. ZEEWEB-580 · Anti-fraude
138 e 43 sub-itens são "erro de pagamento". Causas raiz: ESYSOPS-37022 (Signifyd), ESYSOPS-41799.

| ID | Cenário | Passos | Resultado esperado | Prio |
|---|---|---|---|---|
| CT-FRD-01 | Pagamento legítimo aprovado pelo anti-fraude | Compra de cliente regular com cartão válido | Pagamento aprovado, sem falso positivo | P2 |
| CT-FRD-02 | Transação não autorizada | Cartão recusado e depois outro meio | Mensagem clara, sem bloqueio indevido do cadastro | P2 |
| CT-FRD-03 | Cadastro bloqueado ou banido (suspeita) | Gatilho de fraude, depois pedido de desbloqueio | Bloqueio aplicado, com fluxo de análise e desbloqueio | P2 |
| CT-FRD-04 | Possível fraudador com NF | Pedido com sinais de fraude | A NF não é emitida até a análise (ESYSOPS-41799) | P2 |
| CT-FRD-05 | Exclusão de cadastro | Excluir cadastro banido | Dados tratados conforme a política | P3 |

### 7. PRC-824 · Parceiros: cadastro com falha
Causas raiz: ESYSOPS-39796, ESYSOPS-40294, ESYSOPS-40301, ESYSOPS-40302.

| ID | Cenário | Passos | Resultado esperado | Prio |
|---|---|---|---|---|
| CT-PRC-01 | Cadastro de parceiro completo | Cadastrar com CNPJ válido | Cadastro criado sem status em branco | P2 |
| CT-PRC-02 | Aprovação de cadastro | Aprovar cadastro em análise | Aprovado no portal e no Protheus | P2 |
| CT-PRC-03 | Criação de loja/CNPJ | Criar loja com CNPJ novo | Loja criada (ESYSOPS-40302) | P2 |
| CT-PRC-04 | Cadastro com inconsistência | Dados divergentes entre sistemas | Inconsistência sinalizada e cadastro não aprovado indevidamente | P3 |
| CT-PRC-05 | Cadastro recusado | Recusar cadastro | Status refletido nos sistemas | P3 |

### 8. ZEEWEB-601 · Pedidos Storefront/Warehouse Zee
Temas variados: cliente banido, promoção não aplicada, validação de telefone, estoque x site, pedido sem avanço.

| ID | Cenário | Passos | Resultado esperado | Prio |
|---|---|---|---|---|
| CT-ZEE-01 | Promoção aplicada | Comprar item em promoção, incluindo "leve mais pague menos" | Promoção aplicada (ESYSOPS-39716) | P2 |
| CT-ZEE-02 | Disponibilidade de estoque | Comparar o site com o estoque | Sem divergência (ESYSOPS-42186) | P2 |
| CT-ZEE-03 | Avanço de pedido | Pedido após o pagamento | O pedido evolui em todas as etapas, sem ficar parado (ESYSOPS-42204) | P2 |
| CT-ZEE-04 | Validação de telefone e alteração de cadastro | Informar e alterar telefone | A validação funciona e o cadastro é atualizado | P3 |
| CT-ZEE-05 | Avanço da sacola e falha de endereço | Avançar na sacola com endereço válido | Avança sem erro (ESYSOPS-33705, ESYSOPS-33381) | P3 |

### 9. ZEEWEB-600 · Pagamentos Zee
Temas: erro de pagamento (37), ressarcimento Pix (34), pedido não integrado, cobrança duplicada. Causas raiz: ESYSOPS-34772, ESYSOPS-34209, ESYSOPS-36423.

| ID | Cenário | Passos | Resultado esperado | Prio |
|---|---|---|---|---|
| CT-PAG-01 | Pagamento com cartão | Pagar com cartão, incluindo CVV de 4 dígitos | Aprovado (ESYSOPS-34209) | P2 |
| CT-PAG-02 | Cobrança duplicada | Duplo clique ou reenvio do pagamento | Uma única cobrança (ESYSOPS-34772) | P2 |
| CT-PAG-03 | Pagamento aprovado integra | Pagar e conferir a integração | Pedido integrado (ESYSOPS-36423) | P2 |
| CT-PAG-04 | Carta de estorno e comprovante | Solicitar estorno | A carta e o comprovante são gerados | P3 |
| CT-PAG-05 | Valor diferenciado | Comparar o total entre Zee e Petz | Totais iguais (ESYSOPS-32998, ESYSOPS-36843) | P3 |

### 10. ELITE-1813 · Alarmes de média de vendas
Alarmes de monitoramento. Os casos testam a regra de alarme e a causa-base.

| ID | Cenário | Passos | Resultado esperado | Prio |
|---|---|---|---|---|
| CT-ALM-01 | Alarme "média de vendas acima do esperado" | Simular volume acima do limite em desktop e mobile | O alarme dispara uma vez e depois se normaliza | P2 |
| CT-ALM-02 | Alarme "abaixo do esperado" | Simular queda de vendas | O alarme dispara | P3 |
| CT-ALM-03 | Pedidos aprovados e não pagos | Gerar pedidos aprovados sem pagamento | O alarme dispara e não gera falso positivo | P2 |
| CT-ALM-04 | Fila aguardando integração com o Protheus | Aumentar a fila acima do limite | O alarme dispara (também em SQS/DLQ) | P2 |

---

## P3 – Média (posições 11 a 20)

| # | Incidente | Caso de teste (resumo) | Resultado esperado |
|---|---|---|---|
| 11 | FID-4369 Cashpetz | CT-CSH-01: compra elegível credita Cashpetz. CT-CSH-02: Cashpetz não é cancelado indevidamente (ESYSOPS-38277). CT-CSH-03: clientes Ouro ou superior recebem 5% (ESYSOPS-38943) | Crédito correto, sem cancelamento indevido |
| 12 | PRC-273 Cupom/comissão | CT-CPM-01: alterar cupom de parceiro. CT-CPM-02: cupom inativo ou inválido é rejeitado. CT-CPM-03: comissão calculada só com motivo | Cupom e comissão coerentes |
| 13 | ZEEWEB-604 Zee Portal | CT-PTL-01: excluir cadastro e cadastro duplicado. CT-PTL-02: alterar telefone | Dados atualizados sem duplicidade |
| 14 | ZEEWEB-568 Pix Zee | CT-PIXZ-01: ressarcimento Pix Zee e Pagar.me, com comprovante | Estorno único e comprovante emitido |
| 15 | ZEEWEB-1032 B2B Prático | CT-B2B-01: cliente com pendência financeira é bloqueado. CT-B2B-02: limite de crédito. CT-B2B-03: cadastro de usuário com complemento de endereço | Regras aplicadas e integração com o Protheus |
| 16 | POCTJ-281 Vinculação do plano | CT-PLN-01: vincular plano de saúde pet. CT-PLN-02: microchip duplicado no CadPetz. CT-PLN-03: migração de plano | Vínculo único e consistente |
| 17 | ERP-132 Integração Protheus | CT-ERP-01: pedido pago integra. CT-ERP-02: fila alta e DLQ sinalizam e reprocessam | Sem pedido preso |
| 18 | LG-5346 Transportadora | CT-TRP-01: pedido é enviado à transportadora (Lets, Uber, Magalu). CT-TRP-02: reenvio. CT-TRP-03: NF sem divergência | Sem pedido em "aguardando envio" |
| 19 | SRV-19955 Adote | CT-ADT-01: login de ONG. CT-ADT-02: pet aparece na vitrine. CT-ADT-03: devolução de pet | Fluxo de adoção sem erro |
| 20 | POCTJ-282 Moura | CT-MOU-01: cancelar atendimento integrado. CT-MOU-02: ajuste de unidade e "de-para". CT-MOU-03: contrato de adoção | Integração consistente |

---

## Fora deste escopo
- A página lista 333 incidentes e 2.233 bugs. Cobri os 20 incidentes de maior recorrência. Os demais, incluindo bugs isolados, não foram convertidos.
- Os incidentes já "Done" ou "Cancelled" ficaram de fora, seguindo o critério da página.
- Os próximos no ranking são SRV-18719 (Cadastro de Pet), ESYSOPS-36650 (pedidos parados com status pendente), SUBS-5296 (recorrências de assinaturas) e PED-2677 (falha no envio ao ODM).
