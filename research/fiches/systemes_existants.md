# Inventaire exhaustif — systèmes de traduction impliquant le fon

> Consolidé le 2026-12-14 à partir de 4 recherches parallèles (HF API, littérature/ACL Anthology, services web, datasets). Sources : UNICEF WCARO NLP Landscape, HF, IWSLT 2025, Wikipedia.

## A. Meilleurs scores publics (fon→fr)

| Rang | Système | Type | Score | Accès |
|---|---|---|---|---|
| 1 | **esacodeorg/trad-fon** | MADLAD-400-3B fine-tuné | chrF++ **52.4**, BLEU 38.4 (500 phrases) | HF gated (demande) |
| 2 | **LIA/ELYADATA** (IWSLT 2025) | ST pipeline : ASR + NLLB-1.3B fine-tuné | ST BLEU **39.6** (mais c'est audio→texte) | papier seul |
| 3 | **ElFuegoX/fon-fr-lstm** | LSTM from scratch, ~39k paires | BLEU 14.03, chrF 33.29 | HF public |
| 4 | **Claude Opus 4.6** | LLM zero-shot | chrF ~34.7 (fon→eng) | API |
| 5 | **Gemini 3 Pro** | LLM zero-shot | SpBLEU 18.7 / chrF 41.5 (fon→eng) | API |
| 6 | **GMU** (IWSLT 2025) | SeamlessM4T-v2 fine-tuné ST | BLEU 31.96 (audio→texte) | GitHub |
| 7 | **masakhane/m2m100_418M_fon_fr_rel_news** | M2M-100 fine-tuné | BLEU 7.81 (LAFAND) | HF public |
| 8 | **nellaw/nllb-fongbe-french-translation** | NLLB-600M fine-tuné | BLEU 10.29 (fr→fon seulement) | HF public |
| 9 | **NLLB-200 base** | Multilingue | ~BLEU 18 (MAFAND) | HF public |
| 10 | **Google Translate** | Service | non publié, qualité faible rapportée | web/API |

## B. Modèles MT open source (HF) — liste complète

### Multilingues de base
| Modèle | Sens | Taille | Licence |
|---|---|---|---|
| facebook/nllb-200-distilled-600M / 1.3B / 3.3B / 54B | fon_Latn↔fra_Latn (+198) | 600M-54B | CC-BY-NC ⚠️ |
| google/madlad400-3b-mt / 7.2b / 10.7b | fon↔450 langues | 3-10.7B | Apache-2.0 |
| google/madlad400-8b/10.7b-lm | few-shot | 8-10.7B | Apache-2.0 |
| jknafou/nllb-200-3.3B-ct2-float16 | idem NLLB | 3.3B | CC-BY-NC |
| finanfa-tech/nllb-fr-fon-v1 | fr↔fon | 600M | non spécifiée, CT2 int8 CPU |

### Fine-tunés fon↔fr (communauté)
| Modèle | Base | Sens | Score | Licence |
|---|---|---|---|---|
| **esacodeorg/trad-fon** | MADLAD-3B | bidirectionnel | chrF++ 52.4/34.2 | Apache + CC-BY data, gated |
| masakhane/m2m100_418M_{fon_fr,fr_fon}_rel_news (+_ft) | M2M-100 | 1 sens chacun | BLEU 7.81 / 4.96 | AFL-3.0 |
| masakhane/{mbart50,afrimbart,afrimt5,afribyt5,mt5,byt5}_{fon_fr,fr_fon}_news | mbart/mt5/byt5 | 1 sens chacun | non rapporté (README vides) | AFL-3.0 |
| nellaw/nllb-fongbe-french-translation | NLLB-600M | fr→fon | BLEU 10.29 | CC-BY-NC |
| NazifToure/mbart-{fr-fon,french-fon}-opus | mbart-50 | fr→fon | non rapporté (586k paires OPUS) | MIT |
| ElFuegoX/fon-fr-lstm (3 variantes) | LSTM from scratch | fon→fr | BLEU 14.03 max | non spécifiée |
| Zelyanoth/traduction_fon_french | MADLAD-3B PEFT | ? | BLEU 4.26 | non spécifiée |
| Zelyanoth/my_fon_translation_model | NLLB ? | ? | non rapporté | non spécifiée |
| Leonel-Maia/nllb_fon_fr | NLLB-600M | ? | en cours | non spécifiée |

## C. Services / produits

### Grands acteurs
| Service | Fon ? | Note |
|---|---|---|
| Google Translate | ✅ | Ajouté 27/06/2024 (contributeurs IamYourClounon). Tons ignorés. API payante. |
| DeepL, Microsoft/Azure, Amazon, Yandex, Apple, PROMT, SYSTRAN, Lingvanex | ❌ | vérifié |
| IBM Watson LT | retiré déc. 2024 | — |
| Translate.com, Smartcat, Crowdin, Matecat | ❓ incertain | pas de liste publique |
| TranslateShell / Lingva / SimplyTranslate | ✅ indirect | frontends Google Translate |
| LibreTranslate | ❓ | dépend de l'instance (NLLB/MADLAD dispo) |
| Firefox Translations (Bergamot) | ❌ | pas de modèle fon |

### Produits africains / dédiés fon
| Service | Sens | Accès | Note |
|---|---|---|---|
| **esacode** | fon↔fr | web + HF gated (demande envoyée 14/12, ~48h) | fine-tune MADLAD, 55+ langues africaines ; collection "African languages" : reco-fon, reco-ewe, reco-peul |
| **IA TonCanva** | fr↔fon + TTS | web freemium | produit dédié |
| **JML Traduction** | fon↔fr speech+texte | web démo | projet J'aime Ma Langue |
| **GBETCHE** | fon↔fr/en | API REST + APK | hackathon, Whisper+OpenAI |
| **Vambo AI** | fon↔50+ langues | API payante | vambo.ai/languages/fon |
| **Yodi API** (Togo) | fon_Latn↔autres | API payante | docs.yodi.tg |
| **Translate API 229 langues** | fon↔autres | API freemium | api229langues.vercel.app |
| Parlons Fongbe Traducteur | fr↔fon | web gratuit | 2 moteurs parallèles |
| TranslatorMind / AnythingTranslate | en↔fon | web gratuit | génériques |
| Dictionnaires (Lexilogos, fongbebenin, apps mobiles) | fr↔fon | web/app | lexique, pas MT |

### Apps mobiles
FTranslator, LexiFɔngbè, Dictionnaire Fongbé-Français, Dico des Langues Béninoises (Play Store).

## D. LLMs généralistes (zero/few-shot)

| Modèle | Score fon↔eng (FLORES+, 10 éch.) | Note |
|---|---|---|
| Gemini 3 Pro Preview | SpBLEU 18.7 / chrF 41.5 | meilleur LLM testé |
| Claude Opus 4.6 | SpBLEU 11.6 / chrF 34.7 | bon sur tons/diacritiques |
| Gemini 2.5 Pro | SpBLEU 12.2 / chrF 32.3 | |
| Claude Sonnet 4 | ~4.97 BLEU (autre étude) | |
| GPT-5 | faible (SAHARA ~2.8-3.2 SpBLEU) | |
| Gemini 2.5 Flash | très faible | |
| Open LLMs : MaLA-LM mala-500-10b-v2, goldfish fon_latn_full, Qwen/Llama | couverture faible | à tester en few-shot |

**Attention papier** : "Evaluating LLMs for Hausa and Fongbe MT" (arXiv 2606.22269) — Fongbe ~3x pire que Hausa en BLEU ; métriques auto peu fiables pour le fon (MRL 2026) → **éval humaine native indispensable**.

## E. Recherche / speech→text fon→fra (IWSLT 2025)

| Équipe | Approche | ST BLEU test | Code |
|---|---|---|---|
| LIA/ELYADATA | cascade ASR(HuBERT/AfriHuBERT)+NLLB-1.3B ft | **39.6** | non |
| Organisateurs (FFSTC-2) | cascade + E2E | 39.60 / 28.43 | non |
| GMU | SeamlessM4T-v2 ft E2E | 31.96 | ✅ github.com/mct10/IWSLT2025_LowRes_ST |
| JHU | ensemble MBR | 5.60 | non |

Corpus : **FFSTC-2** (61h audio fon→fr, IMSP, restreint). ASR composants : MMS-300m-ft (WER 9.48%), AfriHuBERT, whisper-ft.

## F. Explicitement SANS fon

DeepL, Microsoft/Azure, Amazon, Yandex, Apple, PROMT, SYSTRAN, Lingvanex, Firefox/ Bergamot, M2M-100 base, SeamlessM4T (pas de fon natif — seulement via fine-tune), OPUS-MT/Helsinki (pas de paire), Papago.

## G. Ordre de test proposé

1. **esacodeorg/trad-fon** — demander l'accès gated ; meilleur score public
2. **NLLB-200-3.3B** — référence standard (et 600M pour comparaison esacode)
3. **MADLAD-400-3B-mt** — base Apache-2.0
4. **Google Translate API** — baseline grand public
5. **Gemini 3 Pro / Claude Opus** — LLM zero-shot
6. **ElFuegoX/fon-fr-lstm** — baseline LSTM public
7. **masakhane m2m100 fon_fr_rel_news** — baseline community
8. Produits (TonCanva, Vambo, Yodi, GBETCHE) — test manuel si accès
