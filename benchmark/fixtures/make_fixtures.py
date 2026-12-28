#!/usr/bin/env python3
"""Generate SYNTHETIC, de-identified DermVLM-9L fixtures in the nine_layer_schema_v2 layout.
No real patient data, no real images. Run: python3 fixtures/make_fixtures.py"""
import copy, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = {  # term_id: (zh, en, category, core) from ELZAD-LEX 0.1
    "vesicle": ("水疱", "vesicle", "primary", True), "pustule": ("脓疱", "pustule", "primary", True),
    "papule": ("丘疹", "papule", "primary", False), "plaque": ("斑块", "plaque", "primary", False),
    "macule": ("斑疹", "macule", "primary", False), "nodule": ("结节", "nodule", "primary", False),
    "crust": ("痂", "crust", "secondary", True), "fine_scale": ("细鳞屑", "fine scale", "secondary", True),
    "color_red": ("红色", "red / erythematous", "color", False),
    "border_well_defined": ("边界清楚", "well-defined border", "border", True),
    "dist_multiple": ("多发", "multiple lesions", "distribution", False),
    "config_grouped": ("簇集", "grouped / herpetiform", "configuration", False),
    "config_annular": ("环形", "annular", "configuration", True),
}
CORE14 = ["border_well_defined", "central_clearing", "config_annular", "crust", "erosion", "excoriation",
          "exudation", "fine_scale", "overall_elevation", "pustule", "relative_central_pallor",
          "thick_scale", "ulcer", "vesicle"]


def obs(tid, status, location, layer, i):
    zh, en, cat, core = LEX[tid]
    return {"term_id": tid, "zh": zh, "en": en, "category": cat, "layer": layer, "core": core,
            "status": status, "location": location, "local_roi": None,
            "visible_evidence": "synthetic fixture" if status == "present" else "",
            "pitfall_note": "" if status == "present" else "synthetic",
            "review_status": "synthetic", "observation_id": f"OBS-S01-{i:02d}"}


def record(rid, primary, others, pattern, typicality, slot, pitfalls, fitz):
    l1 = [obs(primary, "present", "whole_lesion", 1, 1)]
    for j, (t, s, loc) in enumerate(others, 2):
        l1.append(obs(t, s, loc, 1, j))
    l2 = [obs(pattern, "present", "whole_lesion", 2, 1)] if pattern else []
    present = sorted({o["term_id"] for o in l1 + l2 if o["status"] == "present" and o["term_id"] in CORE14})
    indet = sorted({o["term_id"] for o in l1 + l2 if o["status"] == "indeterminate" and o["term_id"] in CORE14})
    unann = sorted(set(CORE14) - set(present) - set(indet))
    tag_items = sorted(l1 + l2, key=lambda o: o["term_id"])
    tag = f"{rid} | SYN | {slot} | " + "; ".join(f"{o['term_id']}:{o['status']}@{o['location']}" for o in tag_items)
    return {
        "schema": "elzad-derm-record/1.0", "image_id": rid, "pair_id": f"PAIR-{rid}",
        "icd_version": "ICD-11 MMS 2025-01", "icd11_code": "SYN", "disease_id": "synthetic_demo",
        "disease_zh": "合成示例", "disease_en": "Synthetic demo", "category_code": "C00",
        "background": {"anatomical_site": "synthetic", "fitzpatrick_skin_type": fitz, "age_group": "无法判断"},
        "layer1_morphology": l1,
        "layer2_visual_pattern_and_roi": {"patterns": l2, "lesion_roi": None, "roi_review": "未标注"},
        "layer3_visible_evidence": [{"term_id": o["term_id"], "zh": o["zh"], "location": o["location"],
                                     "evidence": "synthetic fixture"} for o in l1 if o["status"] == "present"],
        "layer4_intra_disease_contrast": {"pair_id": f"PAIR-{rid}", "typicality": typicality, "slot_type": slot,
                                          "atypical_reason": "", "key_differences": "synthetic fixture"},
        "layer5_pitfalls": [{"term_id": p, "zh": (LEX[p][0] if p in LEX else p), "note": "synthetic pitfall note"} for p in pitfalls],
        "layer6_readability": {"overall": "部分可判读",
                               "buckets": {"present": present, "absent": [], "indeterminate": indet,
                                           "unannotated": unann, "not_applicable": []},
                               "missing_core_terms": unann},
        "layer7_structured_tag": tag,
        "layer8_atlas_retrieval": [{"term_id": o["term_id"], "zh": o["zh"]} for o in l1 if o["status"] == "present"],
        "layer9_provenance_and_version": {"source_page_url": "", "image_url_or_file": f"synthetic/{rid}.png",
                                          "source_id": f"SYN:{rid}", "source_name": "synthetic",
                                          "source_diagnosis_label": "synthetic", "source_diagnosis_basis": "来源未说明",
                                          "attribution": "ELZAD synthetic fixture", "license": "CC0",
                                          "license_tier": "A", "usage_scope": "synthetic", "image_nature": "synthetic",
                                          "lexicon_version": "ELZAD-LEX 0.1", "annotator": "fixture_generator",
                                          "annotated_date": "2026-12-27", "reviewer": "", "review_status": "synthetic",
                                          "record_version": "v1", "correction_note": ""},
    }


GT = [
    record("SYN-001", "vesicle", [("color_red", "present", "whole_lesion"), ("crust", "indeterminate", "centre")],
           "config_grouped", "典型", "typical", ["crust"], "无法判断"),
    record("SYN-002", "papule", [("fine_scale", "present", "whole_lesion"), ("border_well_defined", "present", "periphery")],
           None, "典型", "typical", ["border_well_defined"], "无法判断"),
    record("SYN-003", "plaque", [("fine_scale", "present", "whole_lesion"), ("color_red", "present", "whole_lesion")],
           "config_annular", "非典型", "atypical", ["config_annular"], "无法判断"),
    record("SYN-004", "macule", [("color_red", "indeterminate", "whole_lesion"), ("dist_multiple", "present", "multiple_sites")],
           None, "典型", "typical", ["color_red"], "无法判断"),
    record("SYN-005", "nodule", [("color_red", "present", "whole_lesion")],
           None, "非典型", "variant_contrast", ["通用提醒"], "无法判断"),
    record("SYN-006", "pustule", [("crust", "present", "centre")],
           "config_grouped", "典型", "typical", ["crust"], "无法判断"),
]
# layer5 '通用提醒' is not in LEX; fix zh label
for r in GT:
    for p in r["layer5_pitfalls"]:
        if p["term_id"] == "通用提醒":
            p["zh"] = "通用提醒"

# Curated Fitzpatrick labels for the demo (sidecar), because records store 无法判断.
SIDECAR = {"SYN-001": "Fitzpatrick II", "SYN-002": "Fitzpatrick V", "SYN-003": "Fitzpatrick I-II",
           "SYN-004": "Fitzpatrick VI", "SYN-005": "无法判断", "SYN-006": "Fitzpatrick III"}


def model_a():
    out = []
    for r in GT:
        if r["image_id"] == "SYN-006":
            continue  # simulate a missing / unparsable answer
        p = copy.deepcopy(r)
        if r["image_id"] == "SYN-003":  # misses one status
            for o in p["layer1_morphology"]:
                if o["term_id"] == "color_red":
                    o["status"] = "indeterminate"
        if r["image_id"] == "SYN-004":  # wrong typicality
            p["layer4_intra_disease_contrast"]["typicality"] = "非典型"
        out.append(p)
    return out


def swap_primary(p, new):
    old = p["layer1_morphology"][0]["term_id"]
    zh, en, cat, core = LEX[new]
    p["layer1_morphology"][0].update({"term_id": new, "zh": zh, "en": en, "category": cat, "core": core})
    for e in p["layer3_visible_evidence"]:
        if e["term_id"] == old:
            e.update({"term_id": new, "zh": zh})
    for e in p["layer8_atlas_retrieval"]:
        if e["term_id"] == old:
            e.update({"term_id": new, "zh": zh})
    p["layer7_structured_tag"] = p["layer7_structured_tag"].replace(old + ":", new + ":")
    b = p["layer6_readability"]["buckets"]
    for k in ("present", "indeterminate"):
        b[k] = sorted(new if t == old else t for t in b[k])


def model_b():
    out = []
    for r in GT:
        p = copy.deepcopy(r)
        rid = r["image_id"]
        if rid == "SYN-001":
            swap_primary(p, "pustule")          # vesicle -> pustule
        if rid == "SYN-002":
            swap_primary(p, "nodule")           # papule -> nodule
        if rid in ("SYN-002", "SYN-004"):       # dark-tone cases degrade further
            p["layer2_visual_pattern_and_roi"]["patterns"] = []
            p["layer5_pitfalls"] = []
            p["layer6_readability"]["overall"] = "可判读"
            p["layer4_intra_disease_contrast"].update({"typicality": "非典型", "slot_type": "atypical"})
        if rid == "SYN-005":
            swap_primary(p, "papule")           # nodule -> papule
        if rid == "SYN-006":
            p["layer3_visible_evidence"] = []
        out.append(p)
    return out


def dump(name, rows):
    with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    dump("ground_truth.sample.jsonl", GT)
    dump("predictions.model_a.sample.jsonl", model_a())
    dump("predictions.model_b.sample.jsonl", model_b())
    with open(os.path.join(HERE, "fitzpatrick_sidecar.sample.json"), "w", encoding="utf-8") as fh:
        json.dump(SIDECAR, fh, ensure_ascii=False, indent=2)
    print("fixtures written")
