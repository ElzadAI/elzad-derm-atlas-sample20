# ELZAD Derm 9-Layer Morphology — 20-case Sample Pack

Structured dermatology morphology annotations for evaluating vision-language models, layer by layer.

> **Status:** v1.0 AI-Assisted Structured Standard (Physician Clinical Sign-off Pending).
> **Use:** Strictly non-SaMD research, educational, and VLM morphology-evaluation benchmark use only. Not for clinical diagnosis, triage, screening, or treatment.
> **Operator:** Abuduhake Yilizhati. Contact: elzade776@gmail.com.
> **Hugging Face mirror:** [elzad-derm/elzad-derm-atlas-sample20](https://huggingface.co/datasets/elzad-derm/elzad-derm-atlas-sample20) (gated, automatic approval; same free 20-case sample).
> **Sample contents:** 20 adult commercial-eligible CC BY / CC BY 4.0 images (0 minors/newborns, 0 Tier-B), covering 20 distinct diseases, each with a strict 1:1 whole-image 9-layer structured annotation. The 20 ELZAD annotations are licensed **CC BY-NC 4.0**. Metadata-verified dark-skin cases in this 20-case pack: **2**. No Fitzpatrick grade in this pack is a visual estimate.

## What this is

ELZAD Derm Atlas describes a skin lesion as a structured record with nine layers, using a controlled bilingual vocabulary (**ELZAD-LEX 0.1**, 65 terms, Chinese/English) and ICD-11 MMS 2025-01 codes. The sample pack lets you inspect the schema, run the **DermVLM-9L** evaluator, and decide whether the full dataset is useful for your work.

| Layer | Field (`nine_layer_schema_v2.json`) | Content |
|---|---|---|
| header | `schema`, `image_id`, `pair_id`, `icd_version`, `icd11_code`, `disease_id`, `disease_zh`, `disease_en`, `category_code` | identity and ICD-11 mapping |
| background | `background.anatomical_site`, `background.fitzpatrick_skin_type`, `background.age_group` | context; skin type is `无法判断` (cannot determine) in current records |
| L1 | `layer1_morphology[]` | morphology terms: `term_id`, `zh`, `en`, `category`, `core`, `status`, `location`, ... |
| L2 | `layer2_visual_pattern_and_roi` | `patterns[]`, `lesion_roi`, `roi_review` |
| L3 | `layer3_visible_evidence[]` | `term_id`, `zh`, `location`, `evidence` |
| L4 | `layer4_intra_disease_contrast` | `pair_id`, `typicality`, `slot_type`, `atypical_reason`, `key_differences` |
| L5 | `layer5_pitfalls[]` | `term_id`, `zh`, `note` |
| L6 | `layer6_readability` | `overall`, `buckets.{present, absent, indeterminate, unannotated, not_applicable}`, `missing_core_terms` |
| L7 | `layer7_structured_tag` | single structured tag line |
| L8 | `layer8_atlas_retrieval[]` | `term_id`, `zh` |
| L9 | `layer9_provenance_and_version` | source, attribution, `license`, `license_tier`, `lexicon_version`, `review_status`, ... |

Observed enumerations in v2 records:

- L1 `category`: `primary`, `secondary`, `color`, `border`, `surface`, `distribution`
- L2 `category`: `configuration`, `local`
- `status`: `present`, `indeterminate` (the later Track A v2.4 format also uses `absent`)
- `location`: `whole_lesion`, `centre`, `periphery`, `multiple_sites`
- L4 `typicality`: `典型`, `非典型`; `slot_type`: `typical`, `atypical`, `variant_contrast`
- L9 `license_tier`: `A`, `B`

## Record example (synthetic, schema-shaped)

The example below is **synthetic**. It uses the real field names and enumerations of `elzad-derm-record/1.0` but no real image or patient.

```json
{
  "schema": "elzad-derm-record/1.0",
  "image_id": "SYN-001",
  "pair_id": "PAIR-SYN-001",
  "icd_version": "ICD-11 MMS 2025-01",
  "icd11_code": "SYN",
  "disease_id": "synthetic_demo",
  "disease_zh": "合成示例",
  "disease_en": "Synthetic demo",
  "category_code": "C00",
  "background": {"anatomical_site": "synthetic", "fitzpatrick_skin_type": "无法判断", "age_group": "无法判断"},
  "layer1_morphology": [
    {"term_id": "vesicle", "zh": "水疱", "en": "vesicle", "category": "primary", "layer": 1, "core": true,
     "status": "present", "location": "whole_lesion", "local_roi": null, "visible_evidence": "synthetic fixture",
     "pitfall_note": "", "review_status": "synthetic", "observation_id": "OBS-S01-01"},
    {"term_id": "crust", "zh": "痂", "en": "crust", "category": "secondary", "layer": 1, "core": true,
     "status": "indeterminate", "location": "centre", "local_roi": null, "visible_evidence": "",
     "pitfall_note": "synthetic", "review_status": "synthetic", "observation_id": "OBS-S01-02"}
  ],
  "layer2_visual_pattern_and_roi": {
    "patterns": [{"term_id": "config_grouped", "zh": "簇集", "en": "grouped / herpetiform", "category": "configuration",
                   "layer": 2, "core": false, "status": "present", "location": "whole_lesion", "local_roi": null,
                   "visible_evidence": "synthetic fixture", "pitfall_note": "", "review_status": "synthetic",
                   "observation_id": "OBS-S01-01"}],
    "lesion_roi": null,
    "roi_review": "未标注"
  },
  "layer3_visible_evidence": [{"term_id": "vesicle", "zh": "水疱", "location": "whole_lesion", "evidence": "synthetic fixture"}],
  "layer4_intra_disease_contrast": {"pair_id": "PAIR-SYN-001", "typicality": "典型", "slot_type": "typical",
                                    "atypical_reason": "", "key_differences": "synthetic fixture"},
  "layer5_pitfalls": [{"term_id": "crust", "zh": "痂", "note": "synthetic pitfall note"}],
  "layer6_readability": {"overall": "部分可判读",
                         "buckets": {"present": ["vesicle"], "absent": [], "indeterminate": ["crust"],
                                     "unannotated": [], "not_applicable": []},
                         "missing_core_terms": []},
  "layer7_structured_tag": "SYN-001 | SYN | typical | crust:indeterminate@centre; vesicle:present@whole_lesion",
  "layer8_atlas_retrieval": [{"term_id": "vesicle", "zh": "水疱"}],
  "layer9_provenance_and_version": {"source_name": "synthetic", "license": "CC0", "license_tier": "A",
                                    "lexicon_version": "ELZAD-LEX 0.1", "review_status": "synthetic"}
}
```

A later internal format, `elzad-derm-record/2.4`, stores `layer1_morphology` as `{summary_zh, observations[]}`, `layer3_visible_evidence` as `{summary_zh, present_evidence_items[]}`, `layer7_structured_tag` as `{tag_line, dictionary_terms}`, and L2 as free-text `visual_pattern`. The evaluator converts both layouts.

## Why the data is filtered

Commercial and evaluation releases use only a licence-clean subset of upstream images.

- **CC BY-SA removed.** Share-alike terms can extend to adaptations. Keeping them out avoids ambiguity for buyers who train models or build derivative datasets.
- **SCIN Data Use License removed.** Those images are governed by a separate data-use licence, not by CC0 / Public Domain / CC BY.
- **Tier B isolated.** Tier B images are CC BY-NC / CC BY-NC-SA (non-commercial). They are kept in a separate education-only track and never enter paid packs, the API, flashcards or this sample.
- **Other exclusions.** Internal-teaching-only flags, privacy exclusions (including minors and identifiable faces), and unverified licences.

Final workstation inventory, `commercial_pack_20261227` (2026-12-27, PT):

| Item | Count |
|---|---|
| Tier-A-Clean images (pure CC0 / Public Domain / CC BY) | **2,547**, covering **1,532 diseases** |
| Restricted Tier A images separated | **440** = CC BY-SA 317 + SCIN 3 + `internal_teaching_only` 120 (2 images carry both the CC BY-SA and internal-teaching-only reasons) |
| Tier B (non-commercial), excluded | **1,968**; `verify_commercial_firewall.py`: **PASS** (0 violations, 0 SHA-256 overlap) |
| Legacy 9-layer records (`elzad-derm-record/1.0`) strict 1:1 | **1,952 / 2,547** |
| Track A v2.4 whole-image strict 1:1 | **751** |
| Starred core diseases | **141 / 141** |

The earlier figures 2,362 Tier A / 1,004 Tier B came from the 2026-12-24 backup snapshot and are superseded. Both annotation sets are marked *Physician Clinical Sign-off Pending*.

## Sample selection rules

1. Draw 20 records only from Tier-A-Clean images (CC0 / Public Domain / CC BY).
2. Reject any file whose SHA-256 appears in the Tier B registry or the restricted manifest.
3. Prefer records flagged commercial-release eligible, with verified ICD-11 mapping.
4. Cover a spread of primary-lesion types and include both typical and atypical slots.
5. Include the Attribution Index rows for the 20 images (`sample_attribution.csv`).
6. Keep benchmark held-out items out of the public sample.

## Quick start

```bash
# 1. Run the bundled self-test (synthetic fixtures, no data download needed)
python3 benchmark/eval_dermvlm_9l.py --self-test

# 2. Score your model's predictions against the sample ground truth.
#    The evaluator reads the workstation file sample_9layer.json directly (container JSON with items[].nine_layer_record_v24).
python3 benchmark/eval_dermvlm_9l.py \
  --ground-truth sample_9layer.json \
  --predictions my_model_predictions.jsonl \
  --model-name "My-VLM" \
  --out-dir results/

# 3. Compare several models on one leaderboard
python3 benchmark/eval_dermvlm_9l.py \
  --ground-truth sample_9layer.json \
  --predictions "Model-A=a.jsonl" "Model-B=b.jsonl" \
  --out-dir results/
```

Outputs: `<model>.metrics.json`, `<model>.report.md`, `leaderboard.md`.

Real-data format self-test: `python3 benchmark/eval_dermvlm_9l.py --ground-truth sample_9layer.json ...` (reads the 20-case file read-only). Result on 2026-12-27: PASS, exit code 0. 20 records parsed; identity scoring 1.0 overall and on L1–L9; a deliberately perturbed prediction set scored 0.918 and the omitted record was detected.

## Full dataset

The same free 20-case sample is also on Hugging Face: [elzad-derm/elzad-derm-atlas-sample20](https://huggingface.co/datasets/elzad-derm/elzad-derm-atlas-sample20).

Paid commercial tiers are available now via Polar.sh (secure Stripe checkout, instant digital download). Questions: elzade776@gmail.com.

- **[$299 Starter-500 + Eval-100 — Buy](https://buy.polar.sh/polar_cl_CI0pzslPdHJLbmFCmqjF3iluWcOHmuBBXkpZf3TBuOy)** — strictly screened 500-case commercial-eligible adult subset plus the 100-case DermVLM-9L evaluation set. This $299 tier does not include the full 2,547-image Tier-A-Clean inventory.
- **[$1,499 Commercial Ontology Pro — Buy](https://buy.polar.sh/polar_cl_jt5fPW0OCPPT1l19NXEA35d7MYQtAAVLsrSa61VxkxM)** — commercial dataset tier with the 3,337-entry WHO/ICD-11 bilingual ontology catalogue.
- **[$4,999 Enterprise Dataset & License Pack — Buy](https://buy.polar.sh/polar_cl_rblukVtvrTvWelyifrLWCrC6G6Ebb6IbfOkHb12MtOm)** — enterprise dataset and licence pack (digital files and licence only).

All tiers: Research & AI Benchmarking Only — Non-SaMD. Physician Clinical Sign-off Pending. WHO ICD-11 MMS (2025-01), CC BY-ND 3.0 IGO; no WHO endorsement implied.

Licence for paid tiers: `ELZAD_Commercial_Data_License_v1.0.md` in this repository. The free sample annotations remain CC BY-NC 4.0; upstream images remain under their own CC BY / CC BY 4.0 licences.

## Licence

- **ELZAD original 9-layer annotations** in this free 20-case sample: **CC BY-NC 4.0** (Creative Commons Attribution-NonCommercial 4.0 International). You may share and adapt the annotations for non-commercial research and evaluation, with attribution to ELZAD Derm Atlas™, Abuduhake Yilizhati.
- **Upstream images:** the 20 upstream images remain subject to their own **CC BY / CC BY 4.0** licences and attribution, as listed per image in `sample_attribution.csv`. The annotation licence does not relicense those images.
- **Full dataset:** ELZAD Commercial Data License v1.0 (available with the paid dataset packages).

## Citation

ELZAD Derm Atlas™ 9-layer morphology dataset, Abuduhake Yilizhati (operating as ELZAD Derm Atlas™), v1.0.

## Repository layout

| Path | Description |
|---|---|
| images/ | 20 adult commercial-eligible images (byte-identical copies of the approved clean Starter-500 files) |
| sample_attribution.csv | Attribution Index: image_id, disease_id, icd11, author, source, license, source_url |
| sample_9layer.json | 20 strict 1:1 9-layer annotations (Track A v2.4 under items[].nine_layer_record_v24, legacy 1.0 under items[].legacy_9layer_record_v1). Workstation-internal absolute file paths were removed from this copy; annotation content is unchanged. |
| SOURCE_README_sample_pack_20.md | Bilingual sample-pack note, updated to the approved adult clean subset |
| schemas/nine_layer_schema_v2.json | 9-layer record schema |
| benchmark/eval_dermvlm_9l.py, benchmark/fixtures/ | DermVLM-9L evaluator and synthetic self-test fixtures |
| LICENSE_ANNOTATIONS_CC_BY_NC_4.0.txt | Licence notice for the ELZAD annotations (CC BY-NC 4.0) |
| ELZAD_Commercial_Data_License_v1.0.md | ELZAD Commercial Data License v1.0 for paid commercial tiers |
| MANIFEST.json, SHA256SUMS.txt | File list with SHA-256 checksums |

ELZAD teaching prototypes and synthetic illustrations are stylized, AI-assisted educational visuals and are not real clinical photographs.

Contact: elzade776@gmail.com
