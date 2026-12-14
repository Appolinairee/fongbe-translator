# Bench MT fon→fr — résultats

> Corpus : FLORES-200 dev, 997 paires (ou 100 pour le run local CPU). Génération greedy, pas de beams. Métriques sacrebleu : BLEU + chrF.

## Résultats

| Modèle | n | BLEU | chrF | Temps | Notes |
|---|---|---|---|---|---|
| **NLLB-200-1.3B** | 997 | **9.64** | **31.78** | 212s GPU | pic NLLB ; 3.3B légèrement en dessous |
| NLLB-200-3.3B | 997 | 9.43 | 31.75 | 591s GPU | |
| NLLB-200-600M | 997 | 7.74 | 29.04 | 108s GPU | |
| Google Translate (gtx) | 986 | 14.27 | 38.54 | 2279s HTTP | endpoint gratuit sans clé |
| NLLB-200-1.3B | 100 | 14.70 | 38.04 | 933s CPU | ⚠️ 100 premières phrases plus simples — scores n=100 non comparables à n=997 |
| Google Translate (gtx) | 5 | 12.42 | 39.14 | test | idem |
| NLLB-200-600M (fix) | 100 | 12.15 | 34.55 | 583s CPU | ⚠️ même réserve |
| masakhane/m2m100_418M_fon_fr_rel_news | 100 | 6.89 | 29.66 | 1074s CPU | fine-tuné JW300+LAFAND |
| google/madlad400-3b-mt | 997 | 5.15 | 25.39 | 684s GPU | Apache-2.0 |
| masakhane/m2m100_418M_fon_fr_rel_news | 997 | 4.42 | 25.05 | 584s GPU | |
| masakhane/afrimt5_fon_fr_news | 997 | 1.53 | 18.64 | 187s GPU | |
| masakhane/afrimbart_fon_fr_news | 997 | 1.17 | 22.67 | 855s GPU | |
| naziftoure/mbart-fr-fon-opus | 997 | 0.01 | 3.07 | 676s GPU | sortie chinoise, mapping cassé |
| NLLB 600M/1.3B/3.3B v1 | 997 | ~1 | ~14 | — | **bug src_lang, invalidé** |
| madlad-7b-mt-bt | — | — | — | — | OOM T4 (BS32), retest BS8 en file |
| ElFuegoX/fon-fr-lstm | — | — | — | — | tokenizer custom, non chargeable HF |

(kernel Kaggle v2 en file : NLLB 600M/1.3B/3.3B + MADLAD-7B sur 997 phrases)

## Protocole

- Test set : `data_test/flores_dev.parquet` (HF amaniopia/flores-200-fon-fra, 997 paires dev)
- Script local : `bench_mt.py` (transformers, CPU) ; kernel : `kaggle/bench_mt/bench_kaggle.py` (GPU T4)
- Une ligne par essai dans `experiments.csv`
- Limites : FLORES = domaine encyclopédique, pas la cible produit ; éval auto peu fiable pour le fon (MRL 2026) → compléter par éval native

## À faire ensuite

- [ ] esacode trad-fon (accès demandé 14/12)
- [ ] Google Translate API (clé requise)
- [ ] LLMs zero-shot (Gemini/Claude — clés requises)
- [ ] Éval humaine native sur échantillon
