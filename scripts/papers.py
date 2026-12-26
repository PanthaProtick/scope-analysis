#!/usr/bin/env python3
"""One tool for the whole paper set (A* conferences and MICCAI, 2024-2026). Standard library only.

  python3 scripts/papers.py search "conformal|abstention" --year 2026
  python3 scripts/papers.py search "ultrasound" --group miccai --direction embodied --full
  python3 scripts/papers.py trends      # re-tag data/papers.csv and rebuild data/trends.csv

This file is the single source for the theme, direction and inclusion rules.
Edit a rule here, then run "trends".
"""
import argparse, collections, csv, multiprocessing, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPERS, TRENDS = os.path.join(ROOT, "data", "papers.csv"), os.path.join(ROOT, "data", "trends.csv")
YEARS = ("2024", "2025", "2026")
I = re.I

# Themes: any mention in title or abstract. "T:" = task, "M:" = imaging type.
THEMES = {
    'Agents / agentic / tool use': r"\bagent(s|ic)?\b|tool[- ](use|using|calling|augmented)|multi-agent",
    'RL / GRPO reasoning': r"reinforcement learning|\bGRPO\b|\bRLHF|\bDPO\b|reward model|preference optimi",
    'Reasoning / chain-of-thought': r"chain[- ]of[- ]thought|\bCoT\b|\breasoning\b",
    'VLM / MLLM': r"vision[- ]language|\bVLMs?\b|\bMLLMs?\b|\bLVLMs?\b|multimodal (large )?language|multi-modal large language|\bVQA\b|visual question",
    'Foundation models': r"foundation(al)? model",
    'SAM / promptable': r"segment anything|\bSAM[- ]?[23]?\b|promptable|MedSAM",
    'Mamba / SSM': r"mamba|state[- ]space",
    'Diffusion / flow': r"diffusion model|diffusion-based|denoising diffusion|latent diffusion|flow matching|rectified flow|\bdiffusion\b(?! mri|-weighted| tensor)",
    'World model / digital twin / longitudinal': r"world model|digital twin|longitudinal|disease progression|temporal progression|counterfactual",
    'Longitudinal / progression': r"longitudinal|(disease|temporal) (progress|evol)|prior (study|exam|report)|follow-up scan",
    'Counterfactual': r"counterfactual",
    'World model only': r"world[- ](state )?model",
    'Gaussian splatting / NeRF / INR': r"gaussian splat|radiance field|\bNeRF|implicit neural|3DGS|neural representation",
    'Benchmark / dataset': r"\bbenchmark(?!s? (dataset )?(show|demonstrat))\w* (for|to|that|cover|compris|dataset|suite)|new (dataset|benchmark)|introduce \w+,? (a|the first) [^.]{0,60}(dataset|benchmark)|large-scale [^.]{0,40}(dataset|benchmark)",
    'Hallucination / grounding / evidence': r"hallucinat|grounded|grounding|evidence-based|faithful",
    'Uncertainty / calibration / conformal': r"uncertaint|calibrat|conformal",
    'Fairness / bias': r"fairness|demographic|spurious|shortcut",
    'Robustness / domain shift': r"domain (generali|adapt|shift)|distribution shift|out-of-distribution|test-time adapt|cross-domain|cross-center|multi-center",
    'Federated / privacy': r"federated|privacy|unlearning",
    'Continual learning': r"continual|incremental learning|class[- ]incremental|catastrophic forgetting|lifelong",
    'Semi/weak supervision': r"semi-supervised|weakly[- ]supervised|label-efficient|pseudo[- ]label|scribble",
    'Self-supervised pretraining': r"self-supervised|masked (image|auto)|contrastive (learning|pre)",
    'Missing modality': r"(missing|incomplete)[- ](modalit|imaging|sequence)|modality[- ]missing|incomplete multi",
    'Interpretability / concept': r"interpretab|explainab|concept bottleneck",
    'Mechanistic / SAE': r"sparse autoencoder|mechanistic",
    'Efficiency / token compression': r"token (compress|prun|reduc|merg)|lightweight|parameter-efficient|\bLoRA\b|computational(ly)? (cost|effic)",
    'Knowledge distillation': r"distillation",
    'RAG / retrieval': r"retrieval[- ]augmented|\bRAG\b",
    'Causal': r"\bcausal",
    'Synthetic data / generation': r"synthetic (data|image|ct|mri|scan|medical|tumou?r|lesion)|image synthesis|data synthesis|\bsynthesi[sz]",
    'Unified understanding+generation': r"unif\w+ [^.]{0,60}(understanding|comprehension) and generation|understanding and generation",
    'Eye-gaze / human-AI collab': r"eye[- ]?(gaze|track)|\bgaze\b|human-ai|clinician-in-the-loop|human-in-the-loop",
    'T: segmentation': r"segmentation",
    'T: report generation': r"report generation|radiology report|report[- ]writing",
    'T: reconstruction (MRI/CT)': r"(MRI?|CT|CBCT|PET|tomograph\w*|image|sparse-view|undersampled) reconstruction|k-space|inverse problem",
    'T: registration': r"\bregistration\b",
    'T: classification/diagnosis': r"classification|diagnosis",
    'T: survival/prognosis': r"survival|prognos",
    'T: detection/localisation': r"(lesion|object|anomaly|nodule|polyp|tumou?r|disease) detection|localization",
    'T: image translation/synthesis': r"image translation|modality translation|virtual stain|cross-modality synth|stain transfer|image synthesis",
    'M: pathology/WSI': r"histopath|whole[- ]slide|\bWSIs?\b|computational pathology|digital pathology|gigapixel|histolog",
    'M: CT': r"\bCT\b|computed tomography|CBCT",
    'M: MRI': r"\bMRIs?\b|magnetic resonance|\bMR imag",
    'M: X-ray': r"x-?ray|\bCXR|radiograph",
    'M: ultrasound': r"ultraso|echocardi",
    'M: surgical/endoscopy': r"surgical|endoscop|laparosc|colonosc|polyp",
    'M: retina/OCT': r"fundus|retina|\bOCTA?\b|ophthalm",
    'M: skin': r"dermat|dermosc|skin",
    'M: PET': r"\bPET\b",
    'M: spatial omics': r"spatial transcriptom|gene expression|omics|genomic",
    'M: 3D volumetric': r"\b3D\b|volumetric",
}

# Directions: (focus term, required context or None). A paper counts if the focus term is in the title
# or at least twice in the abstract. Names in ANY_MENTION need only one mention.
DIRECTIONS = {
    'Image-grounded reasoning in VLMs': (
        r"\bgrounded\b|\bgrounding\b|hallucinat\w*|visual evidence|\bfaithful\w*|visual(ly)? reasoning|modality collapse",
        r"vision[- ]language|\bVLMs?\b|MLLM|LVLM|language model|\bLLMs?\b"),
    'Abstention / conformal / risk control': (
        r"\bconformal\b(?! (tumou?r|radi|dose|irradi))|\brisk[- ]control\w*|\babst(ain\w*|ention)\b|\bselective (prediction|answer\w*|classification|deferral|referral)|\bto defer\b|\bdefer(s|ral|red)?\b|reject option|\brefusals?\b",
        None),
    'Longitudinal / progression / world models': (
        r"\blongitudinal(ly)?\b(?! (strain|axis|view|plane))|disease (progression|evolution|trajector\w+)|progression (model\w*|predict\w*|forecast\w*)|\bprior (stud(y|ies)|exams?|reports?|scans?)\b|follow-up (scan|exam|imag)\w*|world models?",
        None),
    '3D foundation / pretraining': (
        r"foundation models?|self-supervised|\bpre-?train\w*",
        r"\b3D\b|volumetric"),
    'Test-time / source-free adaptation': (
        r"test[- ]time (adapt\w*|train\w*)|\bTTA\b|source-free",
        None),
    'Agents': (
        r"\bagentic\b|multi-agent|(?<!contrast )(?<!therapeutic )\bagents?\b|tool[- ](use|using|calling|augmented)",
        r"vision[- ]language|\bVLMs?\b|MLLM|LVLM|language model|\bLLMs?\b|agentic"),
    'Fairness / subgroups': (
        r"\b(un)?fair(ness|er)?\b|demographic (bias\w*|dispar\w*|parity|gap)|\bsubgroup (performance|fairness|dispar\w*|gap|robust\w*|bias|analysis|discover\w*)|hidden (subgroup|stratif)\w*|worst-(group|case subgroup)|(sensitive|protected) (attribute|subgroup)s?",
        r"fairness|demographic|subgroup|sensitive attribute|worst-group|stratif|skin tone"),
    'Mechanistic interpretability (incl. SAE)': (
        r"sparse auto-?encoders?|mechanistic intervention\w*|activation patching|dictionary learning",
        r"interpretab|explain|concept"),
    'Model editing / unlearning': (
        r"model editing|knowledge editing|\bunlearning\b",
        None),
    'Pathology + omics': (
        r"spatial transcriptom\w*|gene expression|\b(gen|transcript|prote|multi-?)omics?\b|\bomics\b|\bgenomics?\b",
        r"histolog|histopath|whole[- ]slide|\bWSIs?\b|patholog|H&E"),
    'Gaussian / implicit reconstruction': (
        r"gaussian (splat\w*|primitiv\w*)|implicit neural|\bINRs?\b|\b[34]DGS\b|neural (attenuation|radiance) fields?",
        None),
    'Embodied / robotic action': (
        r"vision[-– ]language[-– ]action|\b\w*VLA\b|\bembodied\b|probe guidance|robotic (ultrasound|scan\w*|colonoscop\w*|manipulation)|autonomous (\w+ )?(scan\w*|navigation|robot\w*)|robot (polic|control)\w*",
        r"robot|probe|surg|autonom"),
    'Clinical validation (reader/prospective)': (
        r"reader stud(?:y|ies)|prospective(?:ly)? (?:\w+ ){0,3}(?:stud|validat|evaluat|cohort|collected data|enrol|clinical)\w*|(?:blinded|expert|radiologist|clinician|pathologist|cardiologist|surgeon|physician|sonographer)s?['’]?(?: \w+){0,3} (?:evaluations?|assessments?|ratings?|user study|study|preference|rated|evaluated|preferred|assessed)\b|user study|turing test",
        None),
    'Registration': (
        r"\bregistration\b",
        None),
}
ANY_MENTION = ("Mechanistic", "Clinical")

# Inclusion rule used to select the A* papers: a medical word in the title, then imaging evidence.
# MICCAI papers were all kept; column astar_rule says whether each would have passed this rule.
TITLE_WORD = r"medic(?!are|aid)|clinic|radiolog|radiograph|\bMRI?\b|\bfMRI|\bCT\b|\bCBCT|\bPET\b|tomograph|patholog|histolog|histopath|whole[- ]slide|\bWSIs?\b|ultraso|echocardi|x-?rays?\b|mammo|tumou?r|lesion|cancer|carcinom|gliom|surg|endoscop|laparosc|colonosc|polyp|retina|fundus|ophthal|\bOCT\b|biomed|brain|neuroimag|cortical|cardiac|coronary|\bheart|vessel|vascular|organs?\b|\blung|\bliver|kidney|prostate|breast|\bskin\b|dermat|dental|tooth|teeth|\bbone|spine|spinal|vertebra|anatom|patient|disease|alzheimer|diagnos|health|hospital|\bcells?\b|nucle(i|us)|microscop|cryo-?e[mt]|biopsy|therap|\bDICOM|angiogra|fetal|knee|diffusion mri|k-space|\bEEG\b|physician|doctor|prognos|survival|stain|\bmed[A-Z]|Med\b|[a-z]Med|Med[A-Z-]"
IMAGING = r"medical (object|data representation|multi-structure|foundation model|referring|detection|image|imaging|vision|visual|video|segmentation|multimodal|multi-modal|vision-language|VQA|volum|scan|report|landmark|anomaly|LVLM|MLLM|VLM|SAM)|biomedical (image|imaging|vision|visual|segmentation|multimodal|VLM|vision-language)|clinical imag|radiolog|radiograph|\bMRIs?\b|\bfMRI|magnetic resonance|\bCT\b|\bCBCT|tomograph|\bPET\b|histopath|histolog|patholog(y|ist|ical) (image|slide|foundation|whole|report|vision|VLM)|(computational|digital) pathology|whole[- ]slide|\bWSIs?\b|ultraso|echocardio|chest x-?ray|\bCXR|x-?ray (image|imaging|angio|report)|mammogra|endoscop|laparosc|colonosc|polyp|fundus|retinal (image|vessel|layer|OCT|scan|photograph)|ophthalm|\bOCTA?\b|dermatolog|dermoscop|skin (lesion|cancer|disease)|neuroimag|microscop|cell segmentation|surgical (video|scene|instrument|phase|tool|image|workflow|robot)|angiogra|dental (image|x|radio|CBCT|panor)|tooth|intraoral|(tumou?r|lesion|organ|vessel) segmentation|diffusion mri|k-space|cryo-?e[mt]|spatial transcriptomics|diffusion-weighted|cytolog|DICOM|intraoperative|gigapixel|placenta|virtual stain|stain(ing)? (transfer|normali)|nucle(i|us) (segment|classif|detect|instance)|\bMR (image|imaging|scan)|\bCMR\b|low-dose|pulmonary (nodule|vessel)|lung nodule|vertebra|glioma|glaucoma|diabetic retinopathy|orthodont|cardiac (image|segm|MR|CT|cine)|immunohistochem|cancer prognosis|cancer survival|nasal"
MEDICAL = r"medic|clinic|patient|diagnos|disease|tumou?r|cancer|lesion|patholog|surg|radiolog|anatom|organ\b|organs\b|tissue|biomed|health"
VISUAL = r"\bimag|visual|vision|segment|scan|slide|video|3D|voxel|pixel|reconstruct"
OFF_TOPIC = r"soybean|timbre|lithic|radar novel|\bplant (image|micro)|on molecules|non-destructive|annular dark field|camouflaged object|quantum|battery|geolog|seismic|materials science|living soy"
NEURO, NEURO_KEEP = r"brain[- ](to|decod|visual|encod|captur|inspired|computer|activity)|(decod|reconstruct)\w* (of |visual |natural |images? |videos? )*.{0,25}(from|with) (human )?(brain|fMRI|EEG)|visual cortex|neural decod|fMRI-to|EEG|fMRI encod|encoding model|brain (alignment|encoding|response)", r"lesion|tumou?r|segmentation|alzheimer|disorder|disease|diagnos|radiolog|report|medical"
CRYO = r"cryo-?e[mt]|cryogenic electron"

_T = {k: re.compile(v, I) for k, v in THEMES.items()}
_D = {k: (re.compile(a, I), re.compile(b, I) if b else None) for k, (a, b) in DIRECTIONS.items()}
_IM = re.compile(IMAGING, I)


def text(p):
    return p["title"] + ". " + p["abstract"]


def themes(p):
    return [k for k, r in _T.items() if r.search(text(p))]


def directions(p):
    if not p["abstract"]:
        return []
    out = []
    for k, (focus, context) in _D.items():
        need = 1 if k.startswith(ANY_MENTION) else 2
        if (focus.search(p["title"]) or len(focus.findall(p["abstract"])) >= need) and (
                context is None or context.search(text(p))):
            out.append(k)
    return out


def astar_rule(p):
    t, a = p["title"], p["abstract"]
    s = t + " " + a
    if not re.search(TITLE_WORD, t, I) or re.search(OFF_TOPIC, t + " ", I) or re.search(CRYO, s, I):
        return False
    if re.search(NEURO, s, I) and not re.search(NEURO_KEEP, t, I):
        return False
    hits = _IM.findall(a)
    n = len({m.group(0).lower() for m in _IM.finditer(a)})
    med, vis = len(re.findall(MEDICAL, s, I)), len(re.findall(VISUAL, s, I))
    return bool((_IM.search(t) and (med or n or not a)) or (n >= 2 and med >= 2 and vis >= 2)
                or (n == 1 and hits and med >= 4 and vis >= 3))


def tag(p):
    return {"themes": "; ".join(themes(p)), "directions": "; ".join(directions(p)),
            "astar_rule": "1" if p["group"] == "astar" else str(int(astar_rule(p)))}


def load():
    with open(PAPERS, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(path, header, rows):
    tmp = path + ".tmp"
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    os.replace(tmp, path)


def trends(_):
    P = load()
    with multiprocessing.Pool(min(6, os.cpu_count() or 1)) as pool:
        for p, tagged in zip(P, pool.imap(tag, P, chunksize=100)):
            p.update(tagged)
    write(PAPERS, P[0].keys(), [p.values() for p in P])
    A = [p for p in P if p["has_abstract"] == "1"]
    groups = {"all": A, "astar": [p for p in A if p["group"] == "astar"], "miccai": [p for p in A if p["group"] == "miccai"]}
    groups["miccai_astar_rule"] = [p for p in groups["miccai"] if p["astar_rule"] == "1"]
    n = {g: collections.Counter(p["year"] for p in X) for g, X in groups.items()}
    tags = {id(p): (set(p["themes"].split("; ")), set(p["directions"].split("; "))) for p in A}
    rows = [["papers", "papers with abstract", g, "count"] + [n[g][y] for y in YEARS] for g in groups]

    def count(X, test):
        c = collections.Counter(p["year"] for p in X if test(p))
        return [c[y] for y in YEARS]

    for k, r in _T.items():
        share = {}
        for g, X in groups.items():
            share[g] = [100 * c / n[g][y] for c, y in zip(count(X, lambda p: k in tags[id(p)][0]), YEARS)]
            rows.append(["theme", k, g, "% title or abstract"] + [round(x, 1) for x in share[g]])
        rows.append(["theme", k, "equal_weight", "% title or abstract"]
                    + [round((a + m) / 2, 1) for a, m in zip(share["astar"], share["miccai"])])
        for g in ("all", "astar", "miccai"):  # titles exist for every paper, so nothing is left out here
            X = [p for p in P if g in ("all", p["group"])]
            total = collections.Counter(p["year"] for p in X)
            c = count(X, lambda p: r.search(p["title"]))
            rows.append(["theme", k, g, "% title only"] + [round(100 * x / total[y], 1) for x, y in zip(c, YEARS)])
    for k in _D:
        for g, X in groups.items():
            rows.append(["direction", k, g, "count"] + count(X, lambda p: k in tags[id(p)][1]))
    write(TRENDS, ["kind", "name", "group", "measure", *YEARS], rows)
    print(f"{len(P)} papers tagged; {len(rows)} rows written to data/trends.csv")


def search(a):
    r = re.compile(a.pattern, I)
    hits = []
    for p in load():
        if (a.year and p["year"] not in a.year) or (a.group and p["group"] != a.group):
            continue
        if a.venue and p["venue"].lower() != a.venue.lower():
            continue
        if a.theme and a.theme.lower() not in p["themes"].lower():
            continue
        if a.direction and a.direction.lower() not in p["directions"].lower():
            continue
        in_title = bool(r.search(p["title"]))
        body = 0 if a.title_only else len(r.findall(p["abstract"]))
        if in_title or body:
            hits.append((in_title, body, p))
    hits.sort(key=lambda h: (-h[0], -h[1], -int(h[2]["year"]), h[2]["title"]))
    by = collections.Counter((h[2]["group"], h[2]["year"]) for h in hits)
    print(f"{len(hits)} papers | " + " | ".join(
        f"{g}: " + " → ".join(str(by[g, y]) for y in YEARS) for g in ("astar", "miccai")))
    for _, _, p in hits[:a.limit or None]:
        print(f"\n{p['venue']} {p['year']}  {p['title']}\n  {p['url']}")
        if a.full:
            print("  " + p["abstract"])
    if a.limit and len(hits) > a.limit:
        print(f"\n... {len(hits) - a.limit} more (use --limit 0 for all)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="find papers in both sets, title matches first")
    s.add_argument("pattern", help="word or regular expression, case ignored")
    s.add_argument("--year", nargs="+", choices=YEARS)
    s.add_argument("--group", choices=("astar", "miccai"))
    s.add_argument("--venue", help="for example CVPR or 'ACM MM'")
    s.add_argument("--theme", help="part of a theme name")
    s.add_argument("--direction", help="part of a direction name")
    s.add_argument("--title-only", action="store_true")
    s.add_argument("--full", action="store_true", help="print abstracts")
    s.add_argument("--limit", type=int, default=20)
    s.set_defaults(run=search)
    sub.add_parser("trends", help="re-tag papers.csv and rebuild trends.csv").set_defaults(run=trends)
    a = ap.parse_args()
    a.run(a)


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        sys.stderr.close()
