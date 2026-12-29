# ELZAD Derm Atlas™ — Commercial Data License Agreement (v1.1)

**Licensor:** Abuduhake Yilizhati, an individual sole proprietor, operating as **ELZAD Derm Atlas™** ("Licensor", "we", "us").
**Licensee:** the individual or legal entity that purchases a license tier and accepts this Agreement ("Licensee", "you").
**Effective date:** the date on which Licensee completes payment for a license tier and accepts this Agreement, either at the checkout of Licensor's merchant-of-record payment provider (Polar) or, for orders placed by invoice, on the date the signed or email-confirmed order that incorporates this Agreement takes effect.
**Version:** 1.1 (2026-12-29)
**Supersedes v1.0.** Change in v1.1: Schedule 1A, Tier 2 row — the Series 2 expansion entitlement is replaced by discretionary update wording; no other term is changed.

---

## 1. Purpose and positioning

1.1 The licensed materials are a **Structured Dermatology Morphology Reference, Medical Education Atlas & AI Evaluation Dataset**. They are licensed solely for **Non-Diagnostic, Research, AI Evaluation & Medical Education Use**.

1.2 **Status disclosure.** The annotations are a **v1.0 AI-Assisted Structured Standard (Board-Certified Physician Clinical Sign-off Pending)**. They were produced with AI-assisted pipelines and have not been signed off by a board-certified dermatologist. Record-level review fields reflect this (for example `review_status` values `待复核` or `AI 初标，待医师审核`).

## 2. Definitions

- **"ELZAD Original Materials"** means the materials created by Licensor, including:
  (a) the **ELZAD 9-layer structured morphology annotations** (record schemas `elzad-derm-record/1.0` as described by `nine_layer_schema_v2.json`, and the later Track A format `elzad-derm-record/2.4`), including layer fields `layer1_morphology`, `layer2_visual_pattern_and_roi`, `layer3_visible_evidence`, `layer4_intra_disease_contrast`, `layer5_pitfalls`, `layer6_readability`, `layer7_structured_tag`, `layer8_atlas_retrieval` and `layer9_provenance_and_version`;
  (b) the **ELZAD-LEX** bilingual (Chinese/English) morphology lexicon (version 0.1 and later additions issued by Licensor);
  (c) the **WHO/ICD-11 bilingual differential atlas** compiled by Licensor (bilingual catalogue entries and differential teaching points mapped to ICD-11 MMS 2025-01 codes);
  (d) the **DermVLM-9L evaluation scripts**, prompts, scoring definitions and benchmark documentation;
  (e) ELZAD-generated prototype/illustrative images that Licensor expressly includes in a package and labels as ELZAD-generated.
- **"Upstream Images"** means third-party clinical photographs that Licensor indexes. Licensor does not own copyright in Upstream Images. They remain subject to their own upstream licence.
- **"Attribution Index"** means the machine-readable ledger supplied with a package listing, for each included Upstream Image, its identifier, source, author/attribution, licence and source URL.
- **"Clean Upstream Set"** means Upstream Images whose upstream licence is **CC0, Public Domain, or CC BY** (any version), after exclusion of all images under **CC BY-SA** (any version), the **SCIN Data Use License**, any **CC BY-NC / CC BY-NC-SA** licence, and any image flagged internal-teaching-only or otherwise restricted.
- **"Tier B Materials"** means images and annotations designated Tier B / education non-commercial (CC BY-NC, CC BY-NC-SA). Tier B Materials are **not** part of any licensed package.
- **"Licensed Materials"** means the ELZAD Original Materials for the purchased tier, together with the Attribution Index and, where the tier includes them, copies of Clean Upstream Set images delivered for convenience.
- **"Derived Outputs"** means models, weights, embeddings, evaluation scores, reports and software that Licensee produces using the Licensed Materials and that do not contain or allow reconstruction of a substantial part of the Licensed Materials.

## 3. What is licensed, and what is not

3.1 **Licensed subject matter.** The paid licence covers the **ELZAD Original Materials**. These are Licensor's own work product.

3.2 **Upstream Images are not relicensed by Licensor.** Copies of Clean Upstream Set images are delivered only as a convenience reference set. Each such image remains governed exclusively by its upstream licence (CC0, Public Domain Mark/dedication, or CC BY). Licensor grants no rights in Upstream Images beyond those the upstream licence already grants to everyone, and makes no representation that it can grant more.

3.3 **CC BY attribution obligation.** Where Licensee uses, reproduces, redistributes or publishes any CC BY Upstream Image, Licensee must comply with the applicable CC BY licence, including giving appropriate credit to the original author, providing a link to the licence, indicating if changes were made, and retaining copyright and licence notices. The Attribution Index is provided to make this possible. Licensee may not remove attribution metadata.

3.4 **Excluded content.** The Licensed Materials exclude: CC BY-SA images; SCIN Data Use License images; all Tier B Materials; images flagged internal-teaching-only; images excluded for privacy reasons (including images of minors and identifiable faces); and any image whose licence could not be verified. If Licensee discovers any such item in a delivered package, Licensee must stop using it, notify Licensor, and delete it on request; Licensor will supply a corrected package.

3.5 **Group C / synthetic images.** Any synthetic images included are generated by Licensor from ELZAD 9-layer blueprints under Licensor's clean-room rules, are labelled as synthetic, and are not derived by cloning Tier B images. Synthetic images are not part of benchmark ground truth. ELZAD teaching prototypes and synthetic illustrations are stylized, AI-assisted educational visuals and are not real clinical photographs.

3.6 **WHO/ICD-11 Attribution & Non-Endorsement Notice.** ICD-11 is a classification of the World Health Organization (WHO). Official ICD-11 codes and titles are reproduced unmodified for reference interoperability only. Licensor claims no copyright or ownership in WHO ICD-11 content. The paid licence covers only Licensor's original bilingual curation, morphological mappings, subtype structures and educational differential notes. Licensee must not use the WHO logo or imply that WHO endorses Licensor or any product. Where a package includes WHO/ICD-11 references, the following notice applies:

> WHO ICD-11 Attribution & Non-Endorsement Notice:
> This package references codes and official titles from the International Classification of Diseases, 11th Revision (ICD-11), Mortality and Morbidity Statistics (MMS 2025-01), © World Health Organization (WHO), licensed under Creative Commons Attribution-NoDerivs 3.0 IGO (CC BY-ND 3.0 IGO) (https://creativecommons.org/licenses/by-nd/3.0/igo/). Official ICD-11 codes and titles are reproduced unmodified for reference interoperability only; Licensor claims no copyright or ownership in WHO ICD-11 content. All paid licensing fees apply solely to ELZAD Derm Atlas™ original bilingual curation, morphological mappings, subtype structures, and educational differential notes. WHO does not endorse ELZAD Derm Atlas™, its creator, or any commercial product or service, and use of the WHO logo is not permitted.

## Schedule 1 — Current release inventory (workstation pack of 2026-12-27, final)

This schedule records the inventory of the current release. It is descriptive and does not change the licence terms above. The package manifest delivered with each order states the exact contents of that order.

| Item | Count / status |
|---|---|
| **Tier-A-Clean** upstream images (pure CC0 / Public Domain / CC BY) | **2,547 images**, covering **1,532 diseases** |
| Restricted Tier A images separated and excluded | **440 images**: CC BY-SA 317 + SCIN Data Use License 3 + `internal_teaching_only` 120 (2 images are both CC BY-SA and internal-teaching-only, so the three reasons sum to 440 without double counting) |
| Tier B (education, non-commercial) | **1,968 images**, excluded. Workstation firewall check `verify_commercial_firewall.py`: **PASS** (0 licence violations, 0 SHA-256 overlap with Tier B) |
| Legacy per-image 9-layer records (`elzad-derm-record/1.0`) strictly aligned 1:1 to Tier-A-Clean images | **1,952 / 2,547** (the other 595 images were added in later batches and have no legacy 9-layer record) |
| Track A v2.4 records (`elzad-derm-record/2.4`) strictly aligned 1:1 to a whole Tier-A-Clean image | **751 images** |
| Starred core diseases | **141 / 141** covered by the three-modality teaching prototypes; 117 of the 141 have at least one Tier-A-Clean photograph |
| Free 20-case sample | 20 distinct diseases (8 common, 5 rare, 7 darker skin), all CC BY / CC BY 4.0, each with a strict 1:1 9-layer annotation |
| Annotation status | Both annotation sets: **v1.0 AI-Assisted Structured Standard (Board-Certified Physician Clinical Sign-off Pending)** |

The figures 2,362 (Tier A) and 1,004 (Tier B) that appeared in earlier planning notes came from the 2026-12-24 backup snapshot and are superseded by this schedule.

### Schedule 1A — Tier scope (what each tier actually delivers)

The 2,547-image Tier-A-Clean inventory above describes the upstream licence-clean pool. It is **not** the delivery of any single tier. Each tier delivers only the contents stated below and in the package manifest delivered with that order.

| Tier | Scope of delivery |
|---|---|
| **Tier 1 — Starter ($299): Starter-500 + DermVLM-9L Eval-100** | A strictly screened **500-image commercial-eligible subset** (458 diseases, 27 catalogue chapters; every image `commercial_release_eligible = true`; no newborn, infant or minor images), with its 7-column Attribution Index and ELZAD 9-layer annotations, **plus the 100-case DermVLM-9L evaluation benchmark** (100 distinct diseases) and the DermVLM-9L evaluation script. Tier 1 does **not** include the full 2,547-image Tier-A-Clean archive and does not include the 3,337-entry ontology. The subset contains **9 metadata-verified dark-skin cases**, including 1 without a Fitzpatrick grade; luminance-proxy estimates are not verified Fitzpatrick grades. The 37 high-risk cases in Eval-100 are **VLM morphology-evaluation benchmark cases (non-diagnostic, not for clinical triage or screening)**. |
| **Tier 2 — Commercial Ontology & Pro Corpus ($1,499)** | A **strictly gated commercial-eligible corpus** (only images with `commercial_release_eligible = true`, excluding newborn, infant and minor images), delivered with its Attribution Index and ELZAD 9-layer annotations, plus the 100-case DermVLM-9L evaluation benchmark, the **3,337-entry WHO/ICD-11 bilingual ontology** (`who_catalog_v1.json` and `subtypes_diff_v1.json`, subject to Section 3.6), and **ELZAD-LEX**. The current Tier 2 release delivers the **500 strictly verified commercial-eligible images** of the Starter-500 subset. If and when the Licensor, at its sole discretion, releases further images that pass the same commercial-eligibility gate (`commercial_release_eligible = true`, 0 minors) as an update to the Tier 2 corpus within the same major version, Tier 2 Licensees will receive that update at no extra charge. The Licensor has no obligation to release any additional images, and no minimum number or release date is promised. Tier 2 does not deliver unverified images or the unrestricted 2,547-image archive. |
| **Tier 3 — Enterprise Custom SOW ($4,999+; enterprise retainer $8,000–$25,000/month)** | The Tier 2 contents, plus the team scope in Section 4 and any extras written in the signed order or statement of work (for example agreed Group C clean-room synthetic images). For Tier 3 enterprise orders and SOWs, Licensor's total liability is capped at the **fees paid by that Licensee in the 12 months before the claim arose** (see Section 13.2). Each Tier 3 contract or SOW is subject to Licensor's legal review before signature. |


## 4. Licence tiers

The tier purchased determines the scope below. Prices are in US dollars, one-time, unless stated otherwise on the product page or in the order.

| Tier | Price | Licensee | Permitted scope |
|---|---:|---|---|
| **Research / Indie** | **$299** | One named individual, or one academic or non-profit research group of up to 3 named users | Internal, non-commercial research, study and AI evaluation. Publication of aggregate results, scores and figures permitted with attribution (Section 6). No use in a product or service offered to third parties, paid or free. |
| **Commercial Startup** | **$1,499** | One legal entity with fewer than 50 employees and contractors combined, including affiliates under common control | All Research / Indie rights, plus internal commercial use: training, fine-tuning, evaluating and validating Licensee's own models and internal tools; use inside Licensee's own products provided the Licensed Materials themselves are not exposed, extractable or redistributed. Includes updates released by Licensor for the same major version for 12 months from the Effective date. |
| **Custom Team** | **$4,999** | One legal entity, any size, as named in the order | All Commercial Startup rights, plus up to 10 named users, priority support, and, where agreed in the order, up to 200 Group C clean-room synthetic images targeted at agreed gaps. Any additional terms are only valid if written in the order and signed or confirmed in writing by Licensor. |

4.1 A tier is granted to the named Licensee only. Contractors may use the Licensed Materials solely for Licensee's benefit, under confidentiality obligations no less protective than this Agreement, and count toward user or size limits.

4.2 Upgrades: a Licensee who upgrades pays the difference between tiers, as offered by Licensor.

## 5. Licence grant

Subject to payment and compliance with this Agreement, Licensor grants Licensee a **non-exclusive, non-transferable, non-sublicensable, revocable (only under Section 11)** licence to use the ELZAD Original Materials within the purchased tier, worldwide, for the term in Section 11.

## 6. Attribution

6.1 Publications, benchmarks, model cards, dataset cards and product documentation that report results obtained with the Licensed Materials must credit: **"ELZAD Derm Atlas™ 9-layer morphology dataset, Abuduhake Yilizhati (operating as ELZAD Derm Atlas™)"**, with the dataset version.

6.2 Upstream Image attribution is governed by Section 3.3.

## 7. Restrictions

Licensee shall not, and shall not permit any third party to:

1. **redistribute, resell, sublicense, rent, lend, publish, upload or otherwise share the original dataset** or any substantial part of it, including the annotations, ELZAD-LEX, the differential atlas, the Attribution Index as a standalone product, or any ELZAD-generated prototype/synthetic images, whether free or paid, including on public repositories, dataset hubs or model hubs;
2. share credentials, download links or copies outside the licensed users;
3. use the Licensed Materials to build or offer a dataset, benchmark, API or product whose primary value is access to the Licensed Materials themselves;
4. represent the annotations as physician-verified, clinically validated, or approved by any regulator, while sign-off is pending;
5. use the Licensed Materials for diagnosis, treatment decisions, triage of patients, or any clinical decision affecting an individual, or market any output as a diagnostic result;
6. attempt to re-identify any person depicted, or combine the materials with other data for that purpose;
7. remove or alter proprietary notices, synthetic-image labels, licence notices or attribution;
8. use Tier B Materials obtained from any other source together with the Licensed Materials in a commercial product and attribute the result to ELZAD.

Derived Outputs may be used, published and commercialised within the purchased tier, provided they comply with this Section 7.

Nothing in Section 7 restricts Licensee's independent rights in Upstream Images under their own CC0, Public Domain, or CC BY licences.

## 8. Evaluation and benchmark use

8.1 Licensee may report DermVLM-9L scores. Public leaderboard submissions to Licensor, if offered, must identify the model, version, prompting setup and date.

8.2 Licensee shall not publish held-out benchmark items, answers or ground-truth labels supplied as private evaluation sets, and shall not train on them.

## 9. Intellectual property

As between the parties, Licensor retains all rights in the ELZAD Original Materials. No rights are granted except as expressly stated. Feedback may be used by Licensor without obligation.

## 10. Updates and delivery

10.1 Delivery is by download link after payment. Licensor may correct errors and issue updated versions. Updates are included only as stated for the tier.

10.2 **Merchant of Record & Refunds.** When Licensee checks out through Polar.sh, Polar.sh is the Merchant of Record: it is the seller of record for that checkout and is responsible for collecting payment, issuing the receipt or invoice, and collecting and remitting applicable VAT and U.S. sales tax. ELZAD (Abuduhake Yilizhati) remains the Licensor and grants the licence. After the digital dataset download link has been delivered, fees are not refundable for a change of mind or for any other reason, except where the delivered files are corrupted or do not match the delivered package manifest. Business-to-business orders, including orders of $1,499 to $4,999 and above, are preferably invoiced and checked out through Polar.sh so that Polar.sh remains the Merchant of Record.

## 11. Term and termination

11.1 The licence lasts unless terminated. It terminates automatically if Licensee materially breaches Sections 3.3, 7 or 8 and fails to cure within 15 days after notice, or immediately for redistribution of the original dataset.

11.2 On termination Licensee must stop using the Licensed Materials and delete all copies, except Derived Outputs already lawfully created may be retained unless the breach was redistribution. Backup copies may be retained only as required by law and remain subject to this Agreement.

## 12. Disclaimer of warranties

THE LICENSED MATERIALS ARE PROVIDED **"AS IS"** AND **"AS AVAILABLE"**. TO THE MAXIMUM EXTENT PERMITTED BY LAW, LICENSOR DISCLAIMS ALL WARRANTIES, EXPRESS OR IMPLIED, INCLUDING MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, ACCURACY, COMPLETENESS, NON-INFRINGEMENT, AND ANY WARRANTY THAT THE ANNOTATIONS ARE CLINICALLY CORRECT. LICENSOR DOES NOT WARRANT THAT UPSTREAM LICENCE INFORMATION IS FREE OF ERROR, ALTHOUGH IT IS COMPILED IN GOOD FAITH FROM SOURCE METADATA.

## 13. Limitation of liability

TO THE MAXIMUM EXTENT PERMITTED BY LAW, LICENSOR SHALL NOT BE LIABLE FOR INDIRECT, INCIDENTAL, SPECIAL, CONSEQUENTIAL OR PUNITIVE DAMAGES, OR FOR LOSS OF PROFITS, DATA OR GOODWILL, OR FOR ANY CLINICAL OUTCOME. LICENSOR'S TOTAL LIABILITY ARISING OUT OF THIS AGREEMENT SHALL NOT EXCEED THE AMOUNT PAID BY LICENSEE FOR THE LICENCE GIVING RISE TO THE CLAIM.

13.2 **Tier 3 Enterprise Custom SOW cap.** For Tier 3 Enterprise Custom SOW orders ($4,999 and above, including enterprise retainers), Licensor's total aggregate liability arising out of this Agreement and the applicable order or SOW shall not exceed the **fees paid by Licensee to Licensor for the applicable order or SOW in the twelve (12) months immediately preceding the event giving rise to the claim** ("12-month fees paid" cap). Licensor does not accept uncapped indemnities.

## 14. Indemnity

Licensee will indemnify Licensor against third-party claims arising from Licensee's use of the Licensed Materials in breach of this Agreement, including clinical or diagnostic use, failure to attribute CC BY images, or redistribution.

## 15. Governing law

This Agreement is governed by the laws of the State of California, USA, without regard to conflict-of-law rules. Courts located in California have jurisdiction, unless mandatory law provides otherwise.

## 16. General

Entire agreement; amendments only in writing by Licensor; severability; no assignment by Licensee without Licensor's written consent; notices by email to the addresses used at purchase. The Non-Diagnostic Use & Medical Disclaimer (Annex A) forms part of this Agreement.

**Acceptance.** By completing purchase and ticking the acceptance box, or by signing or confirming by email an order that incorporates this Agreement, Licensee agrees to this Agreement and Annex A.

**Sales channels.** Licences are sold through Polar, which acts as merchant of record for checkout, receipts and applicable sales tax or VAT, or directly by signed order and invoice (with Form W-9 supplied on request). The contracting licensor remains Abuduhake Yilizhati, operating as ELZAD Derm Atlas™.

---

# Annex A — Non-Diagnostic Use & Medical Disclaimer

**ELZAD Derm Atlas™ — Non-Diagnostic, Research, AI Evaluation & Medical Education Use Only**

1. **Not a medical device and not for diagnosis.** The Licensed Materials, the ELZAD Derm Atlas website, evaluation scripts and any outputs are **not** intended to diagnose, treat, cure, mitigate or prevent any disease, and must not be used for clinical decisions about any person. They are not a substitute for assessment by a qualified clinician.

2. **Regulatory positioning.** The materials are positioned as a structured morphology reference, educational atlas and AI evaluation dataset. They are **not offered** as software that analyses a patient's skin image to return a diagnosis or diagnostic recommendation. Licensee must not deploy them, or models trained on them, in a way that would make Licensee's product a regulated medical device without obtaining any clearance, approval or other authorisation required by the U.S. Food and Drug Administration or other regulators. Licensee is solely responsible for its own regulatory classification. This positioning is intended to stay entirely outside the scope of FDA-regulated medical devices (including device Clinical Decision Support software under FDA's January 29, 2026 CDS guidance); it is not an official regulatory determination.

3. **Annotation status.** **v1.0 AI-Assisted Structured Standard (Board-Certified Physician Clinical Sign-off Pending).** Labels may contain errors, including disease-prior labels marked `indeterminate`, unverified ICD-11 mappings, and automated drafts. Skin type (`background.fitzpatrick_skin_type`) is recorded as `无法判断` ("cannot determine") for nearly all current records and must not be treated as a skin-tone label.

4. **No endorsement.** References to WHO, ICD-11, FDA, universities or model vendors are descriptive only and do not imply endorsement.

5. **Image provenance.** Upstream Images belong to their original authors and are used under CC0, Public Domain or CC BY terms as listed in the Attribution Index. Depicted conditions are as labelled by sources and may be wrong. ELZAD teaching prototypes and synthetic illustrations are stylized, AI-assisted educational visuals and are not real clinical photographs.

6. **Emergency.** If you think you may have a medical emergency, contact a doctor or emergency services immediately.

---

Licensor: **Abuduhake Yilizhati**, operating as **ELZAD Derm Atlas™**
Contact: elzade776@gmail.com
