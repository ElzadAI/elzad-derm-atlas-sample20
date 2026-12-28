#!/usr/bin/env python3
"""
DermVLM-9L evaluation harness (ELZAD Derm Atlas) - v1.0 framework.

Scores vision-language-model predictions against ELZAD 9-layer ground truth.
Field names follow nine_layer_schema_v2.json (record schema "elzad-derm-record/1.0").
Records written in the later Track A format "elzad-derm-record/2.4" are converted
to the v2 layout on load.

Standard library only. Python 3.9+.

Usage:
  python3 eval_dermvlm_9l.py --ground-truth ground_truth.jsonl \
      --predictions predictions.jsonl --model-name "Model X" --out-dir results/
  python3 eval_dermvlm_9l.py --predictions "A=a.jsonl" "B=b.jsonl" --ground-truth ground_truth.jsonl
  python3 eval_dermvlm_9l.py --self-test        # runs on bundled synthetic fixtures
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import re
import sys
from collections import Counter, defaultdict

EVAL_VERSION = "dermvlm-9l-eval/1.0"
HERE = os.path.dirname(os.path.abspath(__file__))

LAYER_KEYS = {
    1: "layer1_morphology",
    2: "layer2_visual_pattern_and_roi",
    3: "layer3_visible_evidence",
    4: "layer4_intra_disease_contrast",
    5: "layer5_pitfalls",
    6: "layer6_readability",
    7: "layer7_structured_tag",
    8: "layer8_atlas_retrieval",
    9: "layer9_provenance_and_version",
}
# L9 holds source/licence metadata that a model cannot infer from pixels, so it is
# reported but excluded from the headline score unless --include-layer9 is passed.
DEFAULT_SCORED_LAYERS = [1, 2, 3, 4, 5, 6, 7, 8]

STATUS_PRESENT = "present"

# ELZAD-LEX 0.1 primary-lesion term_ids (rollout_141/work/lex.py, category 'primary')
PRIMARY_TERMS = {
    "macule", "patch", "papule", "plaque", "nodule", "tumor_mass", "wheal",
    "vesicle", "bulla", "pustule", "cyst", "comedo", "telangiectasia",
    "purpura", "burrow",
}
PRIMARY_EN = {
    "macule": "macule", "patch": "patch", "papule": "papule", "plaque": "plaque",
    "nodule": "nodule", "tumor_mass": "tumour / mass", "wheal": "wheal",
    "vesicle": "vesicle", "bulla": "bulla", "pustule": "pustule", "cyst": "cyst",
    "comedo": "comedo", "telangiectasia": "telangiectasia",
    "purpura": "purpura / petechiae", "burrow": "burrow",
}

FITZ_DARK = {"IV", "V", "VI"}
FITZ_LIGHT = {"I", "II", "III"}
ROMAN = {"1": "I", "2": "II", "3": "III", "4": "IV", "5": "V", "6": "VI",
         "I": "I", "II": "II", "III": "III", "IV": "IV", "V": "V", "VI": "VI"}
UNKNOWN_ZH = "无法判断"


SAMPLE_PACK_SCHEMA_PREFIX = "elzad/sample-pack-20-9layer/"
ALIGNED_SCHEMA_PREFIX = "elzad/tier-a-clean-9layer-aligned/"


def unwrap_container_item(item, prefer="v24"):
    """Unwrap one item of a workstation container JSON into a 9-layer record.

    sample_pack_20/sample_9layer.json items carry the record under
    "nine_layer_record_v24" (Track A v2.4) and optionally "legacy_9layer_record_v1".
    tier_a_clean_9layer_aligned.json items carry "track_A_units" (list) and
    "legacy_9layer_record". Plain records are returned unchanged.
    Sample-level fields (sample_no, sample_group, image_file, licence) are kept
    on the record under "_sample_meta" for reporting only.
    """
    if not isinstance(item, dict):
        return item
    nested_keys = ("nine_layer_record_v24", "legacy_9layer_record_v1", "legacy_9layer_record", "track_A_units")
    if not any(k in item for k in nested_keys):
        return item
    rec = None
    if prefer == "legacy":
        rec = item.get("legacy_9layer_record_v1") or item.get("legacy_9layer_record")
    if not isinstance(rec, dict):
        rec = item.get("nine_layer_record_v24")
    if not isinstance(rec, dict):
        units = item.get("track_A_units")
        if isinstance(units, list):
            whole = [u for u in units if isinstance(u, dict) and not u.get("is_split_crop")]
            if len(whole) == 1:
                rec = whole[0]
    if not isinstance(rec, dict):
        rec = item.get("legacy_9layer_record_v1") or item.get("legacy_9layer_record")
    if not isinstance(rec, dict):
        # image with no aligned annotation (e.g. Batches 1-6 additions): keep a stub so
        # container counts stay exact; it carries no layer fields and is not scorable.
        rec = {"image_id": item.get("image_id"), "_no_9layer_record": True}
    rec = dict(rec)
    if not rec.get("image_id") and item.get("image_id"):
        rec["image_id"] = item["image_id"]
    meta = {k: item[k] for k in ("sample_no", "sample_group", "image_file", "license", "disease_en",
                                "star_core_disease", "track_A_alignment_status") if k in item}
    if meta:
        rec["_sample_meta"] = meta
    return rec


def read_records(path, prefer="v24"):
    """Read JSONL, a JSON array of records, or a workstation container JSON
    ({"schema": ..., "items": [...]}) such as sample_pack_20/sample_9layer.json."""
    with open(path, encoding="utf-8-sig") as fh:
        text = fh.read()
    doc = None
    try:
        doc = json.loads(text)
    except json.JSONDecodeError:
        doc = None
    if isinstance(doc, list):
        return [unwrap_container_item(x, prefer) for x in doc]
    if isinstance(doc, dict):
        for key in ("items", "records"):
            if isinstance(doc.get(key), list) and "layer1_morphology" not in doc:
                return [unwrap_container_item(x, prefer) for x in doc[key]]
        return [unwrap_container_item(doc, prefer)]
    rows = []
    for n, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            raise SystemExit(f"{path}:{n}: invalid JSON ({exc})")
        if isinstance(obj, dict) and isinstance(obj.get("items"), list) and "layer1_morphology" not in obj:
            rows.extend(unwrap_container_item(x, prefer) for x in obj["items"])
            continue
        if not isinstance(obj, dict):
            raise SystemExit(f"{path}:{n}: each line must be a JSON object")
        rows.append(unwrap_container_item(obj, prefer))
    return rows


def read_jsonl(path):
    return read_records(path)


def record_id(rec):
    for key in ("unit_id", "image_id", "id"):
        v = rec.get(key)
        if isinstance(v, str) and v:
            return v
    return None


def normalise_record(rec):
    """Return a record shaped like nine_layer_schema_v2 (elzad-derm-record/1.0)."""
    out = dict(rec)
    l1 = rec.get("layer1_morphology")
    if isinstance(l1, dict):  # v2.4: {"summary_zh": ..., "observations": [...]}
        out["layer1_morphology"] = list(l1.get("observations") or [])
    l2 = rec.get("layer2_visual_pattern_and_roi")
    if isinstance(l2, dict) and "patterns" not in l2:  # v2.4 stores visual_pattern text
        l2 = dict(l2)
        l2["patterns"] = []
        l2["_visual_pattern_text"] = l2.get("visual_pattern", "")
        out["layer2_visual_pattern_and_roi"] = l2
    l3 = rec.get("layer3_visible_evidence")
    if isinstance(l3, dict):  # v2.4: {"present_evidence_items": [...]}
        out["layer3_visible_evidence"] = list(l3.get("present_evidence_items") or [])
    l7 = rec.get("layer7_structured_tag")
    if isinstance(l7, dict):  # v2.4: {"tag_line": ..., "dictionary_terms": {...}}
        out["layer7_structured_tag"] = l7.get("tag_line", "")
    return out


def obs_list(value):
    if isinstance(value, list):
        return [o for o in value if isinstance(o, dict)]
    return []


def term_status_map(observations):
    m = {}
    for o in observations:
        tid = o.get("term_id")
        if not isinstance(tid, str) or not tid:
            continue
        m[tid] = o.get("status", STATUS_PRESENT)
    return m


def prf(tp, fp, fn):
    p = tp / (tp + fp) if (tp + fp) else (1.0 if fn == 0 else 0.0)
    r = tp / (tp + fn) if (tp + fn) else (1.0 if fp == 0 else 0.0)
    f = 2 * p * r / (p + r) if (p + r) else 0.0
    return p, r, f


def set_f1(gt_set, pr_set):
    gt_set, pr_set = set(gt_set), set(pr_set)
    tp = len(gt_set & pr_set)
    fp = len(pr_set - gt_set)
    fn = len(gt_set - pr_set)
    if not gt_set and not pr_set:
        return 1.0
    return prf(tp, fp, fn)[2]


def norm_text(s):
    if s is None:
        return ""
    return re.sub(r"\s+", " ", str(s).strip().lower())


TAG_ITEM = re.compile(r"([A-Za-z0-9_\-]+)\s*:\s*([A-Za-z_]+)")


def parse_layer7(tag):
    """Parse 'IMG | code | slot | term:status@location; ...' into term -> status."""
    if isinstance(tag, dict):
        tag = tag.get("tag_line", "")
    if not isinstance(tag, str) or not tag:
        return {}
    body = tag.split("|")[-1] if "|" in tag else tag
    out = {}
    for chunk in body.split(";"):
        m = TAG_ITEM.match(chunk.strip())
        if m:
            out[m.group(1)] = m.group(2).lower()
    return out


FITZ_RE = re.compile(
    r"(?<![A-Z])(VI|IV|V|III|II|I|[1-6])(?:\s*[\u2013\-\u2014/]\s*(VI|IV|V|III|II|I|[1-6]))?(?![A-Z])"
)


def parse_fitzpatrick(rec, sidecar=None, rid=None):
    """Return (group, raw); group in {'dark','light','unknown'}.

    Order: background.fitzpatrick_skin_type (v2), then
    layer2_visual_pattern_and_roi.fitzpatrick_visual_estimate (v2.4), then an
    optional sidecar {record_id: label}. A range counts as dark only if every
    value is IV-VI and as light only if every value is I-III; mixed ranges such
    as III-IV are 'unknown'.
    """
    raw = None
    bg = rec.get("background")
    if isinstance(bg, dict):
        raw = bg.get("fitzpatrick_skin_type")
    if not raw or UNKNOWN_ZH in str(raw):
        l2 = rec.get("layer2_visual_pattern_and_roi")
        if isinstance(l2, dict) and l2.get("fitzpatrick_visual_estimate"):
            raw = l2.get("fitzpatrick_visual_estimate")
    if (not raw or UNKNOWN_ZH in str(raw)) and sidecar and rid in sidecar:
        raw = sidecar[rid]
    if raw is None:
        return "unknown", None
    text = str(raw)
    if UNKNOWN_ZH in text:
        return "unknown", text
    m = FITZ_RE.search(text.upper().replace("FITZPATRICK", " "))
    if not m:
        return "unknown", text
    vals = [ROMAN[m.group(1)]]
    if m.group(2):
        vals.append(ROMAN[m.group(2)])
    if all(v in FITZ_DARK for v in vals):
        return "dark", text
    if all(v in FITZ_LIGHT for v in vals):
        return "light", text
    return "unknown", text


def score_record(gt, pr):
    scores = {}

    # L1 morphology: term-set F1 (0.7) + status agreement on shared terms (0.3)
    gt_l1 = obs_list(gt.get("layer1_morphology"))
    pr_l1 = obs_list(pr.get("layer1_morphology"))
    gt_m, pr_m = term_status_map(gt_l1), term_status_map(pr_l1)
    f1 = set_f1(gt_m.keys(), pr_m.keys())
    shared = set(gt_m) & set(pr_m)
    if shared:
        status_agree = sum(gt_m[t] == pr_m[t] for t in shared) / len(shared)
    else:
        status_agree = 1.0 if not gt_m and not pr_m else 0.0
    scores[1] = 0.7 * f1 + 0.3 * status_agree

    # L2 patterns
    gt_l2 = gt.get("layer2_visual_pattern_and_roi") or {}
    pr_l2 = pr.get("layer2_visual_pattern_and_roi") or {}
    gt_p = term_status_map(obs_list(gt_l2.get("patterns") if isinstance(gt_l2, dict) else []))
    pr_p = term_status_map(obs_list(pr_l2.get("patterns") if isinstance(pr_l2, dict) else []))
    if isinstance(gt_l2, dict) and "patterns" not in gt and isinstance(gt.get("layer2_visual_pattern_and_roi"), dict) \
            and gt_l2.get("_visual_pattern_text") is not None and not gt_p:
        # v2.4 ground truth stores L2 as free text (visual_pattern): exact normalised text match
        pv = pr_l2.get("visual_pattern") if isinstance(pr_l2, dict) else None
        scores[2] = 1.0 if norm_text(gt_l2.get("_visual_pattern_text")) == norm_text(pv) else 0.0
    else:
        scores[2] = set_f1(gt_p.keys(), pr_p.keys())

    # L3 visible evidence
    gt_e = term_status_map(obs_list(gt.get("layer3_visible_evidence"))).keys()
    pr_e = term_status_map(obs_list(pr.get("layer3_visible_evidence"))).keys()
    scores[3] = set_f1(gt_e, pr_e) if "layer3_visible_evidence" in gt else None

    # L4 intra-disease contrast: typicality + slot_type exact match
    gt_l4 = gt.get("layer4_intra_disease_contrast") or {}
    pr_l4 = pr.get("layer4_intra_disease_contrast") or {}
    parts = []
    if isinstance(gt_l4, dict):
        for field in ("typicality", "slot_type"):
            if gt_l4.get(field) not in (None, ""):
                pv = pr_l4.get(field) if isinstance(pr_l4, dict) else None
                parts.append(1.0 if norm_text(gt_l4.get(field)) == norm_text(pv) else 0.0)
    scores[4] = sum(parts) / len(parts) if parts else None

    # L5 pitfalls: term_id set F1
    def pitfall_keys(rec):
        # v2 layout: term_id; v2.4 layout: type (+ note)
        keys = set()
        for o in obs_list(rec.get("layer5_pitfalls")):
            if o.get("term_id"):
                keys.add("term:" + str(o["term_id"]))
            elif o.get("type"):
                keys.add("type:" + norm_text(o["type"]))
        return keys
    scores[5] = set_f1(pitfall_keys(gt), pitfall_keys(pr)) if "layer5_pitfalls" in gt else None

    # L6 readability: overall (0.4) + present bucket F1 (0.3) + indeterminate bucket F1 (0.3)
    gt_l6 = gt.get("layer6_readability") or {}
    pr_l6 = pr.get("layer6_readability") or {}
    if isinstance(gt_l6, dict) and gt_l6:
        pv = pr_l6.get("overall") if isinstance(pr_l6, dict) else None
        ov = 1.0 if norm_text(gt_l6.get("overall")) == norm_text(pv) else 0.0
        gb = gt_l6.get("buckets") or {}
        pb = (pr_l6.get("buckets") or {}) if isinstance(pr_l6, dict) else {}
        f_pres = set_f1(gb.get("present") or [], pb.get("present") or [])
        f_ind = set_f1(gb.get("indeterminate") or [], pb.get("indeterminate") or [])
        scores[6] = 0.4 * ov + 0.3 * f_pres + 0.3 * f_ind
    else:
        scores[6] = None

    # L7 structured tag: F1 on term:status pairs
    if "layer7_structured_tag" in gt:
        gt_7 = parse_layer7(gt.get("layer7_structured_tag"))
        pr_7 = parse_layer7(pr.get("layer7_structured_tag"))
        scores[7] = set_f1({f"{k}={v}" for k, v in gt_7.items()}, {f"{k}={v}" for k, v in pr_7.items()})
    else:
        scores[7] = None

    # L8 atlas retrieval
    def l8_terms(value):
        # v2 layout: list of {term_id, zh}; v2.4 layout: {..., "retrieval_terms": [...]}
        if isinstance(value, dict):
            value = value.get("retrieval_terms") or []
        return {o.get("term_id") for o in obs_list(value) if o.get("term_id")}
    gt_8 = l8_terms(gt.get("layer8_atlas_retrieval"))
    pr_8 = l8_terms(pr.get("layer8_atlas_retrieval"))
    scores[8] = set_f1(gt_8, pr_8) if "layer8_atlas_retrieval" in gt else None

    # L9 provenance: license + source_name agreement (reported; optional in headline)
    gt_l9 = gt.get("layer9_provenance_and_version") or {}
    pr_l9 = pr.get("layer9_provenance_and_version") or {}
    parts = []
    if isinstance(gt_l9, dict):
        for field in ("license", "source_name"):
            if gt_l9.get(field) not in (None, ""):
                pv = pr_l9.get(field) if isinstance(pr_l9, dict) else None
                parts.append(1.0 if norm_text(gt_l9.get(field)) == norm_text(pv) else 0.0)
    scores[9] = sum(parts) / len(parts) if parts else None
    return scores


def primary_terms(observations_l1):
    out = set()
    for o in observations_l1:
        tid = o.get("term_id")
        if not tid or o.get("status", STATUS_PRESENT) != STATUS_PRESENT:
            continue
        if o.get("category") == "primary" or tid in PRIMARY_TERMS:
            out.add(tid)
    return out


def evaluate(gt_rows, pr_rows, scored_layers, sidecar=None):
    gt_by_id, pr_by_id = {}, {}
    for r in gt_rows:
        rid = record_id(r)
        if rid is None:
            raise SystemExit("ground truth record without image_id/unit_id")
        gt_by_id[rid] = normalise_record(r)
    dup = Counter(record_id(r) for r in pr_rows)
    for r in pr_rows:
        rid = record_id(r)
        if rid is not None:
            pr_by_id[rid] = normalise_record(r)

    per_layer_vals = defaultdict(list)
    per_record, missing_preds = [], []
    groups = defaultdict(list)
    primary_conf, primary_stats = Counter(), Counter()

    for rid, gt in gt_by_id.items():
        pr = pr_by_id.get(rid)
        if pr is None:
            missing_preds.append(rid)
        pr = pr or {}
        scores = score_record(gt, pr)
        used = [scores[l] for l in scored_layers if scores.get(l) is not None]
        rec_score = sum(used) / len(used) if used else 0.0
        for l in range(1, 10):
            if scores.get(l) is not None:
                per_layer_vals[l].append(scores[l])
        grp, raw_fitz = parse_fitzpatrick(gt, sidecar, rid)
        groups[grp].append(rec_score)

        gt_primary = primary_terms(obs_list(gt.get("layer1_morphology")))
        pr_primary = primary_terms(obs_list(pr.get("layer1_morphology")))
        if gt_primary:
            primary_stats["gt_records_with_primary"] += 1
            if pr_primary == gt_primary:
                primary_stats["exact"] += 1
            else:
                primary_stats["misclassified"] += 1
                missed = gt_primary - pr_primary
                extra = pr_primary - gt_primary
                if not pr_primary:
                    for g in missed:
                        primary_conf[(g, "(none predicted)")] += 1
                elif missed:
                    for g in missed:
                        for p in (extra or {"(none extra)"}):
                            primary_conf[(g, p)] += 1
                else:
                    for p in extra:
                        primary_conf[("(correct term present)", "+" + p)] += 1
        elif pr_primary:
            primary_stats["primary_predicted_where_gt_has_none"] += 1

        per_record.append({
            "id": rid,
            "score": round(rec_score, 4),
            "prediction_missing": rid in missing_preds,
            "fitzpatrick_group": grp,
            "fitzpatrick_raw": raw_fitz,
            "layers": {f"L{l}": (None if scores.get(l) is None else round(scores[l], 4)) for l in range(1, 10)},
            "gt_primary_present": sorted(gt_primary),
            "pred_primary_present": sorted(pr_primary),
        })

    n = len(gt_by_id)
    overall = sum(r["score"] for r in per_record) / n if n else 0.0

    def mean(xs):
        return sum(xs) / len(xs) if xs else None

    tone = {g: {"n": len(groups.get(g, [])), "mean_score": mean(groups.get(g, []))} for g in ("light", "dark", "unknown")}
    drop = None
    if tone["light"]["mean_score"] is not None and tone["dark"]["mean_score"] is not None:
        drop = tone["light"]["mean_score"] - tone["dark"]["mean_score"]

    return {
        "eval_version": EVAL_VERSION,
        "n_ground_truth": n,
        "n_predictions": len(pr_rows),
        "duplicate_prediction_ids": sorted(k for k, v in dup.items() if v > 1 and k),
        "missing_prediction_ids": missing_preds,
        "extra_prediction_ids": sorted(set(pr_by_id) - set(gt_by_id)),
        "scored_layers": [f"L{l}" for l in scored_layers],
        "overall_score": overall,
        "per_layer": {f"L{l}": {"field": LAYER_KEYS[l], "n": len(per_layer_vals[l]), "mean": mean(per_layer_vals[l]),
                               "in_headline": l in scored_layers} for l in range(1, 10)},
        "skin_tone": {**tone, "drop_light_minus_dark": drop},
        "primary_lesion": {**primary_stats,
                           "top_confusions": [{"gt": g, "pred": p, "count": c} for (g, p), c in primary_conf.most_common(15)]},
        "per_record": per_record,
    }


def pct(x):
    return "n/a" if x is None else f"{100 * x:.1f}%"


def markdown_report(results, model_name, gt_label):
    L = []
    L.append(f"# DermVLM-9L benchmark report: {model_name}")
    L.append("")
    L.append(f"- Evaluator: `{results['eval_version']}` | Generated: {_dt.datetime.now().strftime('%Y-%m-%d %H:%M')} (box local time, PT)")
    L.append(f"- Ground truth: {gt_label} ({results['n_ground_truth']} records) | Predictions: {results['n_predictions']}")
    L.append(f"- Headline score = unweighted mean of {', '.join(results['scored_layers'])}; missing predictions score 0.")
    L.append("")
    L.append(f"## Overall: **{pct(results['overall_score'])}**")
    L.append("")
    L.append("## Per-layer accuracy")
    L.append("")
    L.append("| Layer | Field | Mean score | Records scored | In headline |")
    L.append("|---|---|---:|---:|:---:|")
    for l in range(1, 10):
        d = results["per_layer"][f"L{l}"]
        L.append(f"| L{l} | `{d['field']}` | {pct(d['mean'])} | {d['n']} | {'yes' if d['in_headline'] else 'reported only'} |")
    L.append("")
    st = results["skin_tone"]
    L.append("## Skin-tone analysis (Fitzpatrick IV-VI vs I-III)")
    L.append("")
    L.append("| Group | Records | Mean score |")
    L.append("|---|---:|---:|")
    L.append(f"| Fitzpatrick I-III | {st['light']['n']} | {pct(st['light']['mean_score'])} |")
    L.append(f"| Fitzpatrick IV-VI | {st['dark']['n']} | {pct(st['dark']['mean_score'])} |")
    L.append(f"| Unknown / not assessable | {st['unknown']['n']} | {pct(st['unknown']['mean_score'])} |")
    L.append("")
    if st["drop_light_minus_dark"] is None:
        L.append("Drop (I-III minus IV-VI): **not computable** - one of the two groups has no labelled records. "
                 "In the current ELZAD records `background.fitzpatrick_skin_type` is `无法判断` for nearly every image, "
                 "so curated Fitzpatrick labels (sidecar file) are required before publishing skin-tone results.")
    else:
        L.append(f"Drop (I-III minus IV-VI): **{100 * st['drop_light_minus_dark']:+.1f} percentage points**")
    L.append("")
    pl = results["primary_lesion"]
    gtn = pl.get("gt_records_with_primary", 0)
    L.append("## Primary-lesion misclassification")
    L.append("")
    L.append(f"- Records whose ground truth marks a primary lesion (`category: \"primary\"`) as `present`: {gtn}")
    L.append(f"- Exact primary-lesion set match: {pl.get('exact', 0)}")
    mis = pl.get("misclassified", 0)
    L.append(f"- Misclassified: {mis}" + (f" ({100 * mis / gtn:.1f}%)" if gtn else ""))
    L.append(f"- Primary lesion predicted where ground truth has none present: {pl.get('primary_predicted_where_gt_has_none', 0)}")
    L.append("")
    if pl["top_confusions"]:
        L.append("| Ground-truth primary | Predicted instead | Count |")
        L.append("|---|---|---:|")
        for c in pl["top_confusions"]:
            g = PRIMARY_EN.get(c["gt"], c["gt"])
            p = c["pred"]
            if p.startswith("+"):
                p = "+" + PRIMARY_EN.get(p[1:], p[1:]) + " (spurious extra)"
            else:
                p = PRIMARY_EN.get(p, p)
            L.append(f"| {g} | {p} | {c['count']} |")
        L.append("")
    if results["missing_prediction_ids"]:
        L.append(f"Missing predictions ({len(results['missing_prediction_ids'])}): " + ", ".join(f"`{x}`" for x in results["missing_prediction_ids"][:20]))
        L.append("")
    if results["extra_prediction_ids"]:
        L.append(f"Predictions without ground truth ({len(results['extra_prediction_ids'])}): " + ", ".join(f"`{x}`" for x in results["extra_prediction_ids"][:20]))
        L.append("")
    if results["duplicate_prediction_ids"]:
        L.append("Duplicate prediction ids (last one used): " + ", ".join(f"`{x}`" for x in results["duplicate_prediction_ids"][:20]))
        L.append("")
    L.append("---")
    L.append("ELZAD Derm Atlas - Structured Dermatology Morphology Reference & AI Evaluation Dataset. "
             "Non-diagnostic; research, AI evaluation and medical education use only. "
             "v1.0 AI-assisted structured standard (Board-Certified Physician Clinical Sign-off Pending).")
    return "\n".join(L) + "\n"


def leaderboard_markdown(entries):
    rows = sorted(entries, key=lambda e: e[1]["overall_score"], reverse=True)
    out = ["# DermVLM-9L Leaderboard", "",
           "| Rank | Model | Overall | " + " | ".join(f"L{l}" for l in range(1, 9)) + " | IV-VI drop | Primary misclassified |",
           "|---:|---|---:|" + "---:|" * 8 + "---:|---:|"]
    for i, (name, r) in enumerate(rows, 1):
        cells = [pct(r["per_layer"][f"L{l}"]["mean"]) for l in range(1, 9)]
        d = r["skin_tone"]["drop_light_minus_dark"]
        drop = "n/a" if d is None else f"{100 * d:+.1f} pp"
        pl = r["primary_lesion"]
        gtn = pl.get("gt_records_with_primary", 0)
        mis = f"{pl.get('misclassified', 0)}/{gtn}" if gtn else "n/a"
        out.append(f"| {i} | {name} | {pct(r['overall_score'])} | " + " | ".join(cells) + f" | {drop} | {mis} |")
    out.append("")
    out.append("Scores measure agreement with the ELZAD 9-layer structured morphology standard "
               "(AI-assisted, physician sign-off pending). Not a clinical performance claim.")
    return "\n".join(out) + "\n"


def load_sidecar(path):
    if not path:
        return None
    with open(path, encoding="utf-8-sig") as fh:
        data = json.load(fh)
    if isinstance(data, dict) and "labels" in data and isinstance(data["labels"], dict):
        data = data["labels"]
    return {str(k): v for k, v in data.items()}


def run(gt_path, pred_specs, out_dir, include_layer9=False, sidecar_path=None, gt_label=None):
    scored = list(range(1, 10)) if include_layer9 else list(DEFAULT_SCORED_LAYERS)
    gt_rows = read_jsonl(gt_path)
    sidecar = load_sidecar(sidecar_path)
    os.makedirs(out_dir, exist_ok=True)
    entries = []
    for name, path in pred_specs:
        res = evaluate(gt_rows, read_jsonl(path), scored, sidecar)
        res["model_name"] = name
        safe = re.sub(r"[^A-Za-z0-9_.-]+", "_", name)
        with open(os.path.join(out_dir, f"{safe}.metrics.json"), "w", encoding="utf-8") as fh:
            json.dump(res, fh, ensure_ascii=False, indent=2)
        with open(os.path.join(out_dir, f"{safe}.report.md"), "w", encoding="utf-8") as fh:
            fh.write(markdown_report(res, name, gt_label or os.path.basename(gt_path)))
        entries.append((name, res))
    with open(os.path.join(out_dir, "leaderboard.md"), "w", encoding="utf-8") as fh:
        fh.write(leaderboard_markdown(entries))
    return entries


def self_test():
    fx = os.path.join(HERE, "fixtures")
    gt = os.path.join(fx, "ground_truth.sample.jsonl")
    preds = [("Model-A-synthetic", os.path.join(fx, "predictions.model_a.sample.jsonl")),
             ("Model-B-synthetic", os.path.join(fx, "predictions.model_b.sample.jsonl"))]
    sidecar = os.path.join(fx, "fitzpatrick_sidecar.sample.json")
    for p in [gt, sidecar] + [p for _, p in preds]:
        if not os.path.exists(p):
            print(f"self-test fixture missing: {p}", file=sys.stderr)
            return 1
    out = os.path.join(HERE, "selftest_output")
    entries = run(gt, preds, out, sidecar_path=sidecar, gt_label="synthetic fixtures (not real patient data)")
    res = dict(entries)
    a, b = res["Model-A-synthetic"], res["Model-B-synthetic"]
    problems = []
    for name, r in entries:
        if r["n_ground_truth"] != 6:
            problems.append(f"{name}: expected 6 GT records, got {r['n_ground_truth']}")
        if not 0.0 <= r["overall_score"] <= 1.0:
            problems.append(f"{name}: overall out of range")
    if not a["overall_score"] > b["overall_score"]:
        problems.append("expected Model-A to outscore Model-B")
    if a["missing_prediction_ids"] != ["SYN-006"]:
        problems.append(f"expected Model-A to miss SYN-006, got {a['missing_prediction_ids']}")
    if a["skin_tone"]["drop_light_minus_dark"] is None:
        problems.append("expected skin-tone drop to be computable via sidecar")
    if b["primary_lesion"].get("misclassified", 0) < 1:
        problems.append("expected Model-B to contain a primary-lesion misclassification")
    for fn in ("Model-A-synthetic.metrics.json", "Model-A-synthetic.report.md", "Model-B-synthetic.metrics.json",
               "Model-B-synthetic.report.md", "leaderboard.md"):
        p = os.path.join(out, fn)
        if not os.path.exists(p) or os.path.getsize(p) == 0:
            problems.append(f"missing or empty output {fn}")
    print(leaderboard_markdown(entries))
    if problems:
        print("SELF-TEST FAILED:")
        for p in problems:
            print(" -", p)
        return 1
    print(f"SELF-TEST PASSED. Outputs written to {out}")
    return 0


def parse_pred_spec(spec):
    if "=" in spec and not os.path.exists(spec):
        name, path = spec.split("=", 1)
        return name, path
    return os.path.splitext(os.path.basename(spec))[0], spec


def main(argv=None):
    ap = argparse.ArgumentParser(description="DermVLM-9L evaluation against ELZAD 9-layer ground truth")
    ap.add_argument("--ground-truth", help="ground_truth.jsonl (ELZAD 9-layer records)")
    ap.add_argument("--predictions", nargs="+", help="predictions.jsonl, optionally NAME=path (several allowed)")
    ap.add_argument("--model-name", help="model name when a single predictions file is given")
    ap.add_argument("--out-dir", default="dermvlm_9l_results")
    ap.add_argument("--fitzpatrick-sidecar", help="optional JSON {record_id: 'Fitzpatrick IV'} with curated skin-tone labels")
    ap.add_argument("--include-layer9", action="store_true", help="include L9 provenance in the headline score")
    ap.add_argument("--self-test", action="store_true", help="run on bundled synthetic fixtures")
    args = ap.parse_args(argv)
    if args.self_test:
        return self_test()
    if not args.ground_truth or not args.predictions:
        ap.error("--ground-truth and --predictions are required (or use --self-test)")
    specs = [parse_pred_spec(s) for s in args.predictions]
    if args.model_name and len(specs) == 1:
        specs = [(args.model_name, specs[0][1])]
    entries = run(args.ground_truth, specs, args.out_dir, args.include_layer9, args.fitzpatrick_sidecar)
    print(leaderboard_markdown(entries))
    print(f"Wrote metrics, per-model reports and leaderboard.md to {args.out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
