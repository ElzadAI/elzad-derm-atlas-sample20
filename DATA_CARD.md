# Data Card — ELZAD Derm 9-Layer Morphology Sample Pack (v1.0)

## Summary

| Field | Value |
|---|---|
| Name | ELZAD Derm 9-Layer Morphology — 20-case Sample Pack |
| Publisher | Abuduhake Yilizhati, operating as ELZAD Derm Atlas™ |
| Version | 1.0. Workstation sample: this repository (images/, sample_attribution.csv, sample_9layer.json) (20 cases, CC BY / CC BY 4.0) |
| Modality | Clinical photographs (upstream, licence-clean) + structured JSON annotations |
| Languages | Chinese and English labels |
| Annotation schema | Sample records in `sample_9layer.json` are Track A `elzad-derm-record/2.4` (20/20), stored under `items[].nine_layer_record_v24`; each item also carries the legacy `elzad-derm-record/1.0` record under `items[].legacy_9layer_record_v1` |
| Vocabulary | ELZAD-LEX 0.1 (65 terms) + approved v2.4 additions |
| Classification | ICD-11 MMS 2025-01 |
| Intended use | Strictly non-SaMD research, AI evaluation, and medical education |
| Operator | Abuduhake Yilizhati |
| Images in this pack | 20 adult commercial-eligible CC BY / CC BY 4.0 images; 0 minors/newborns; 0 Tier-B |
| Annotations in this pack | 20 nine-layer structured annotations, licensed CC BY-NC 4.0 |
| Metadata-verified dark-skin cases | 2 |
| Out-of-scope use | Diagnosis, treatment, triage, or any clinical decision about a person |
| Review status | v1.0 AI-Assisted Structured Standard (Physician Clinical Sign-off Pending) |

## Source data

Upstream images come from open sources recorded in `layer9_provenance_and_version.source_name` (Europe PMC, Wikimedia Commons, Open-i, ISIC). Each released image keeps its source URL, author attribution and licence in the Attribution Index.

Catalogue context: 3,337 bilingual WHO/ICD-11 entries in 30 chapters, of which 141 are starred core diseases.

## Licence filtering

Final workstation inventory, `commercial_pack_20261227` (2026-12-27, PT):

| Stage | Count |
|---|---|
| Current live Tier A pool | 2,987 unique images (2,988 records) |
| **Tier-A-Clean** (pure CC0 / Public Domain / CC BY) | **2,547 images**, covering **1,532 diseases** |
| Restricted Tier A images separated | **440** = CC BY-SA 317 + SCIN Data Use License 3 + `internal_teaching_only` 120 (2 images are both CC BY-SA and internal-teaching-only) |
| Tier B education / non-commercial, excluded | **1,968 images** |
| Firewall `verify_commercial_firewall.py` | **PASS**: 0 licence violations, 0 SHA-256 overlap with Tier B, 0 sensitive or withdrawn images |

The figures 2,362 Tier A / 1,004 Tier B (and the CC BY-SA counts discussed with them) came from the 2026-12-24 backup snapshot and are superseded by this inventory.

Rules applied:

1. Keep only CC0, Public Domain and CC BY upstream images.
2. Remove CC BY-SA and SCIN Data Use License images.
3. Keep Tier B (CC BY-NC / CC BY-NC-SA) physically and by hash separate; never include it in paid or public releases.
4. Remove internal-teaching-only and privacy-excluded images.

## Annotation process

- Legacy records: automated pipeline drafts (`auto_pipeline_v1`, `auto_pipeline_r2`, `auto_pipeline_tier_b`, `auto_pipeline_v051_supplement`), `review_status` = `待复核`.
- Track A v2.4 records: `AI 初标，待医师审核`. Within Tier-A-Clean, **751** images have a strict 1:1 whole-image Track A v2.4 alignment.
- Legacy per-image 9-layer records (`elzad-derm-record/1.0`, `review_status` `待复核`): **1,952 / 2,547** Tier-A-Clean images strictly 1:1 aligned; the other 595 are later batch additions without a legacy record.
- Alignment file: the full-dataset alignment file tier_a_clean_9layer_aligned.json. Both annotation sets: **Physician Clinical Sign-off Pending**.
- Structural validation of legacy records against `nine_layer_schema_v2.json`: 0 errors across 3,368 records (schema file's own validation block).

## Known limitations

- **Not physician-verified.** Labels are AI-assisted drafts.
- **Skin type not labelled.** `background.fitzpatrick_skin_type` is `无法判断` in all 3,368 legacy records; in the 2,355 v2.4 records it is undeterminable for 2,325. Fitzpatrick-stratified evaluation needs separately curated labels. Among the 20 cases in this sample, the metadata-verified dark-skin count is **2** (IMG-WHO_2289-T-01, IMG-1G05-T-01). This card does not assign any Fitzpatrick IV–VI grade from visual review, and luminance-proxy candidates are not counted as metadata-verified dark-skin cases.
- **ROI not annotated.** `lesion_roi` and `local_roi` are null in legacy records.
- **Indeterminate labels.** Disease-prior terms not confirmed by the caption are marked `indeterminate`.
- **ICD-11 mapping.** Some catalogue mappings are unverified or flagged as mismatched in internal checks; records with `icd11_verification_status = 待核实` are barred from commercial release by internal policy.
- **Core disease coverage.** The starred core disease set is **141 / 141**, fully covered by three-modality teaching prototypes. 117 of the 141 have at least one Tier-A-Clean real photo.

## Personal data

Images are clinical photographs from public sources. Internal review excluded images for privacy reasons, including minors. Users must not attempt re-identification.

## Licence

Sample annotations: the ELZAD original 9-layer annotations in this free 20-case sample are licensed under **CC BY-NC 4.0** (Creative Commons Attribution-NonCommercial 4.0 International), for non-commercial research and evaluation, with attribution. Upstream images: the 20 upstream images remain subject to their own **CC BY / CC BY 4.0** licences and attribution, as listed per image in the Attribution Index. The CC BY-NC 4.0 licence on the ELZAD annotations does not change those upstream image licences. Full dataset: ELZAD Commercial Data License v1.1.

## Contact

elzade776@gmail.com
