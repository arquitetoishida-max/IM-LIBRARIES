# Relações entre conceitos (MULTILANG #173)

`build_relations.py` gera `relations.json` (chave = english_id, vale para todos os idiomas);
`apply_relations.py` grava nos 4 núcleos como `entries[].related = ["<english_id>|<distância>|<idiomas onde colidem>"]`.

Régua: 1 quase sinônimos · 2 mesmo campo · 3 relacionados de uso. Antônimos e famílias ficam fora.
Fontes: colisões de tradução entre os 13 dicionários, Open English WordNet 2024 (CC BY 4.0, Open English Wordnet Community), vetores spaCy en_core_web_lg (MIT), definições em inglês dos próprios núcleos.
Correção manual: edite `relations.json` (ou acrescente uma lista de exclusões ao script) e rode `apply_relations.py` de novo.
