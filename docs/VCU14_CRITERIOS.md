# VCU14 — critério v2 (dono, 29/12/2026)

**VCU14 = Vocabulário Cotidiano de Uso aos 14 anos.** A sigla vem do português e é criação do ISHIDA MULTILANG: o vocabulário de um jovem nativo de 14 anos como medida para um estrangeiro. Não é lista oficial nem frequência. Texto para Opções/Sobre: `ui/vcu14_about.json` (fonte em português; traduções en, ja, zh; fora de strings.json de propósito: mexer nele dispara build-monolingual-v2).

## Mudança
Antes: 1.220 palavras com `vcu14_rank` (dono achou pouco; meta 1.500–2.000). Agora: **1.710**, **iguais nos quatro idiomas** (en, pt-BR, ja, zh) pelo `english_id`. Ranks anteriores e IDs intactos; os 490 novos recebem ranks a partir de 1254 (append-only), `vcu14_status = provisional-editorial`, `vcu14_criterion = v2-scoreN`. Reprodutível: `scripts/reclassify_vcu14.py`.

## Quem é elegível
Palavra (`kind=word`) sem rank, ativa nos 4 idiomas: sem `core_status` retired/search_only/pending, sem `duplicate_of`/`retired_reason`, nem `excluded-initial-practice` / `regional-variant-en-GB`. Expressões têm grupo próprio; formas (`form`) não entram.

## Nota (0–12), corte ≥ 6
- tier de estudo: cedo / inicial / expansão cotidiana = 3; intermediário = 1; demais = 0
- CEFR aproximado: A1–A2 = 3; B1 = 2; B2 = 1; C1–C2 = 0; sem nível = 1
- JLPT (ja, OpenJLPT, comunitário, não oficial): N5/N4 = 3; N3 = 2; N2 = 1; N1 = 0
- HSK (zh): 1–2 = 3; 3 = 2; 4 = 1; 5+ = 0
Desempate: `study_priority`. Corte 5 daria 1.993 palavras; corte 6 deu 1.710.

## Limites honestos
Rascunho por critério automático, não por julgamento palavra a palavra; revisar no Ishida Revisor. JLPT/HSK/CEFR são referências didáticas aproximadas. Não foi usado histórico de chats (sem acesso). O app (ISHIDA-MULTILANG) precisa exibir o texto do Sobre e criar a faixa 1501–2000 se quiser.
