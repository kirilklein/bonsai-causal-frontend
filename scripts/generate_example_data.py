"""Write synthetic example data to data/: effects.csv, covariates.csv, propensity_scores.csv."""

import csv
import math
import random
from pathlib import Path
from statistics import NormalDist

DATA_DIR = Path(__file__).parent.parent / "data"

ATC_NAMES = {
    "A01AA": "Caries prophylactic agents",
    "A01AB": "Antiinfectives and antiseptics for local oral treatment",
    "A02AD": "Combinations and complexes of aluminium, calcium and magnesium compounds",
    "A02BA": "H2-receptor antagonists",
    "A02BC": "Proton pump inhibitors",
    "A02BX": "Other drugs for peptic ulcer and gastro-oesophageal reflux disease",
    "A03AA": "Synthetic anticholinergics, esters with tertiary amino group",
    "A03FA": "Propulsives",
    "A04AA": "Serotonin (5HT3) antagonists",
    "A05AA": "Bile acid preparations",
    "A06AB": "Contact laxatives",
    "A06AC": "Bulk-forming laxatives",
    "A06AD": "Osmotically acting laxatives",
    "A07AA": "Intestinal antibiotics",
    "A07DA": "Antipropulsives",
    "A07EA": "Corticosteroids acting locally (intestinal)",
    "A07EC": "Aminosalicylic acid and similar agents",
    "A09AA": "Enzyme preparations",
    "A10AB": "Insulins and analogues for injection, fast-acting",
    "A10AC": "Insulins and analogues for injection, intermediate-acting",
    "A10AD": "Insulins and analogues, intermediate- or long-acting combined with fast-acting",
    "A10AE": "Insulins and analogues for injection, long-acting",
    "A10BA": "Biguanides",
    "A10BB": "Sulfonylureas",
    "A10BD": "Combinations of oral blood glucose lowering drugs",
    "A10BF": "Alpha glucosidase inhibitors",
    "A10BG": "Thiazolidinediones",
    "A10BH": "Dipeptidyl peptidase 4 (DPP-4) inhibitors",
    "A10BJ": "Glucagon-like peptide-1 (GLP-1) analogues",
    "A10BK": "Sodium-glucose co-transporter 2 (SGLT2) inhibitors",
    "A10BX": "Other blood glucose lowering drugs, excl. insulins",
    "A11CC": "Vitamin D and analogues",
    "A11DA": "Vitamin B1, plain",
    "A11EA": "Vitamin B-complex, plain",
    "A11GA": "Ascorbic acid (vitamin C), plain",
    "A12AA": "Calcium",
    "A12AX": "Calcium, combinations with vitamin D and/or other drugs",
    "A12BA": "Potassium",
    "A12CC": "Magnesium",
    "B01AA": "Vitamin K antagonists",
    "B01AB": "Heparin group",
    "B01AC": "Platelet aggregation inhibitors excl. heparin",
    "B01AE": "Direct thrombin inhibitors",
    "B01AF": "Direct factor Xa inhibitors",
    "B02AA": "Antifibrinolytic amino acids",
    "B03AA": "Iron bivalent, oral preparations",
    "B03AC": "Iron, parenteral preparations",
    "B03BA": "Vitamin B12 (cyanocobalamin and analogues)",
    "B03BB": "Folic acid and derivatives",
    "B03XA": "Other antianemic preparations",
    "B05BA": "Solutions for parenteral nutrition",
    "B05BB": "Solutions affecting the electrolyte balance",
    "C01AA": "Digitalis glycosides",
    "C01BC": "Antiarrhythmics, class Ic",
    "C01BD": "Antiarrhythmics, class III",
    "C01CA": "Adrenergic and dopaminergic agents",
    "C01DA": "Organic nitrates",
    "C01EB": "Other cardiac preparations",
    "C02AC": "Imidazoline receptor agonists",
    "C02CA": "Alpha-adrenoreceptor antagonists (antihypertensive)",
    "C03AA": "Thiazides, plain",
    "C03AB": "Thiazides and potassium in combination",
    "C03BA": "Sulfonamides, plain (low-ceiling diuretics)",
    "C03CA": "Sulfonamides, plain (high-ceiling diuretics)",
    "C03DA": "Aldosterone antagonists",
    "C03EA": "Low-ceiling diuretics and potassium-sparing agents",
    "C04AD": "Purine derivatives (peripheral vasodilators)",
    "C05AA": "Corticosteroids (antihemorrhoidal)",
    "C07AA": "Beta blocking agents, non-selective",
    "C07AB": "Beta blocking agents, selective",
    "C07AG": "Alpha and beta blocking agents",
    "C08CA": "Dihydropyridine derivatives",
    "C08DA": "Phenylalkylamine derivatives",
    "C08DB": "Benzothiazepine derivatives",
    "C09AA": "ACE inhibitors, plain",
    "C09BA": "ACE inhibitors and diuretics",
    "C09BB": "ACE inhibitors and calcium channel blockers",
    "C09CA": "Angiotensin II receptor blockers (ARBs), plain",
    "C09DA": "Angiotensin II receptor blockers (ARBs) and diuretics",
    "C09DB": "Angiotensin II receptor blockers (ARBs) and calcium channel blockers",
    "C09DX": "Angiotensin II receptor blockers (ARBs), other combinations",
    "C10AA": "HMG CoA reductase inhibitors (statins)",
    "C10AB": "Fibrates",
    "C10AC": "Bile acid sequestrants",
    "C10AX": "Other lipid modifying agents",
    "C10BA": "Combinations of various lipid modifying agents",
    "C10BX": "Lipid modifying agents in combination with other drugs",
    "D01AC": "Imidazole and triazole derivatives (topical antifungals)",
    "D01AE": "Other antifungals for topical use",
    "D01BA": "Antifungals for systemic use",
    "D02AC": "Soft paraffin and fat products",
    "D02AE": "Carbamide products",
    "D05AX": "Other antipsoriatics for topical use",
    "D06AX": "Other antibiotics for topical use",
    "D06BB": "Antivirals for topical use",
    "D07AA": "Corticosteroids, weak (group I)",
    "D07AB": "Corticosteroids, moderately potent (group II)",
    "D07AC": "Corticosteroids, potent (group III)",
    "D07AD": "Corticosteroids, very potent (group IV)",
    "D07CC": "Corticosteroids, potent, combinations with antibiotics",
    "D07XC": "Corticosteroids, potent, other combinations",
    "D10AD": "Retinoids for topical use in acne",
    "D10AE": "Peroxides",
    "D10AF": "Antiinfectives for treatment of acne",
    "D11AH": "Agents for dermatitis, excluding corticosteroids",
    "G01AA": "Antibiotics (gynecological)",
    "G01AF": "Imidazole derivatives (gynecological)",
    "G02CB": "Prolactine inhibitors",
    "G03AA": "Progestogens and estrogens, fixed combinations (contraceptives)",
    "G03AC": "Progestogens (contraceptives)",
    "G03BA": "3-oxoandrosten (4) derivatives (androgens)",
    "G03CA": "Natural and semisynthetic estrogens, plain",
    "G03DA": "Pregnen (4) derivatives",
    "G03DC": "Estren derivatives",
    "G03FA": "Progestogens and estrogens, fixed combinations (hormone therapy)",
    "G03HA": "Antiandrogens, plain",
    "G03XC": "Selective estrogen receptor modulators",
    "G04BD": "Drugs for urinary frequency and incontinence",
    "G04BE": "Drugs used in erectile dysfunction",
    "G04CA": "Alpha-adrenoreceptor antagonists (benign prostatic hypertrophy)",
    "G04CB": "Testosterone-5-alpha reductase inhibitors",
    "H01BA": "Vasopressin and analogues",
    "H02AA": "Mineralocorticoids",
    "H02AB": "Glucocorticoids",
    "H03AA": "Thyroid hormones",
    "H03BB": "Sulfur-containing imidazole derivatives",
    "H04AA": "Glycogenolytic hormones",
    "H05AA": "Parathyroid hormones and analogues",
    "H05BX": "Other anti-parathyroid agents",
    "J01AA": "Tetracyclines",
    "J01CA": "Penicillins with extended spectrum",
    "J01CE": "Beta-lactamase sensitive penicillins",
    "J01CF": "Beta-lactamase resistant penicillins",
    "J01CR": "Combinations of penicillins, incl. beta-lactamase inhibitors",
    "J01DB": "First-generation cephalosporins",
    "J01DC": "Second-generation cephalosporins",
    "J01DD": "Third-generation cephalosporins",
    "J01EA": "Trimethoprim and derivatives",
    "J01EB": "Short-acting sulfonamides",
    "J01EE": "Combinations of sulfonamides and trimethoprim",
    "J01FA": "Macrolides",
    "J01FF": "Lincosamides",
    "J01MA": "Fluoroquinolones",
    "J01XE": "Nitrofuran derivatives",
    "J01XX": "Other antibacterials",
    "J02AC": "Triazole and tetrazole derivatives",
    "J05AB": "Nucleosides and nucleotides excl. reverse transcriptase inhibitors",
    "J05AH": "Neuraminidase inhibitors",
    "J07BB": "Influenza vaccines",
    "L01BA": "Folic acid analogues",
    "L02AE": "Gonadotropin releasing hormone analogues",
    "L02BA": "Anti-estrogens",
    "L02BB": "Anti-androgens",
    "L02BG": "Aromatase inhibitors",
    "L04AA": "Selective immunosuppressants",
    "L04AB": "Tumor necrosis factor alpha (TNF-alpha) inhibitors",
    "L04AD": "Calcineurin inhibitors",
    "L04AX": "Other immunosuppressants",
    "M01AB": "Acetic acid derivatives and related substances",
    "M01AC": "Oxicams",
    "M01AE": "Propionic acid derivatives",
    "M01AH": "Coxibs",
    "M01AX": "Other antiinflammatory and antirheumatic agents, non-steroids",
    "M02AA": "Antiinflammatory preparations, non-steroids for topical use",
    "M03BX": "Other centrally acting muscle relaxants",
    "M04AA": "Preparations inhibiting uric acid production",
    "M04AC": "Preparations with no effect on uric acid metabolism",
    "M05BA": "Bisphosphonates",
    "M05BB": "Bisphosphonates, combinations",
    "M05BX": "Other drugs affecting bone structure and mineralization",
    "N01BB": "Amides (local anesthetics)",
    "N02AA": "Natural opium alkaloids",
    "N02AB": "Phenylpiperidine derivatives",
    "N02AE": "Oripavine derivatives",
    "N02AJ": "Opioids in combination with non-opioid analgesics",
    "N02AX": "Other opioids",
    "N02BA": "Salicylic acid and derivatives",
    "N02BE": "Anilides",
    "N02BF": "Gabapentinoids",
    "N02CC": "Selective serotonin (5HT1) agonists",
    "N03AE": "Benzodiazepine derivatives (antiepileptics)",
    "N03AF": "Carboxamide derivatives",
    "N03AG": "Fatty acid derivatives",
    "N03AX": "Other antiepileptics",
    "N04AA": "Tertiary amines (anticholinergic antiparkinson agents)",
    "N04BA": "Dopa and dopa derivatives",
    "N04BC": "Dopamine agonists",
    "N04BD": "Monoamine oxidase B inhibitors",
    "N05AA": "Phenothiazines with aliphatic side-chain",
    "N05AB": "Phenothiazines with piperazine structure",
    "N05AD": "Butyrophenone derivatives",
    "N05AF": "Thioxanthene derivatives",
    "N05AH": "Diazepines, oxazepines, thiazepines and oxepines",
    "N05AL": "Benzamides",
    "N05AN": "Lithium",
    "N05AX": "Other antipsychotics",
    "N05BA": "Benzodiazepine derivatives (anxiolytics)",
    "N05BB": "Diphenylmethane derivatives",
    "N05CD": "Benzodiazepine derivatives (hypnotics and sedatives)",
    "N05CF": "Benzodiazepine related drugs",
    "N05CH": "Melatonin receptor agonists",
    "N06AA": "Non-selective monoamine reuptake inhibitors",
    "N06AB": "Selective serotonin reuptake inhibitors",
    "N06AX": "Other antidepressants",
    "N06BA": "Centrally acting sympathomimetics",
    "N06DA": "Anticholinesterases",
    "N06DX": "Other anti-dementia drugs",
    "N07BA": "Drugs used in nicotine dependence",
    "N07BB": "Drugs used in alcohol dependence",
    "N07BC": "Drugs used in opioid dependence",
    "N07CA": "Antivertigo preparations",
    "P01AB": "Nitroimidazole derivatives",
    "P01BA": "Aminoquinolines",
    "P02CA": "Benzimidazole derivatives",
    "P03AC": "Pyrethrines, incl. synthetic compounds",
    "R01AA": "Sympathomimetics, plain (nasal)",
    "R01AC": "Antiallergic agents, excl. corticosteroids (nasal)",
    "R01AD": "Corticosteroids (nasal)",
    "R03AC": "Selective beta-2-adrenoreceptor agonists (inhaled)",
    "R03AK": "Adrenergics in combination with corticosteroids or other drugs",
    "R03AL": "Adrenergics in combination with anticholinergics",
    "R03BA": "Glucocorticoids (inhaled)",
    "R03BB": "Anticholinergics (inhaled)",
    "R03DA": "Xanthines",
    "R03DC": "Leukotriene receptor antagonists",
    "R05CB": "Mucolytics",
    "R05DA": "Opium alkaloids and derivatives (cough suppressants)",
    "R06AA": "Aminoalkyl ethers",
    "R06AD": "Phenothiazine derivatives (antihistamines)",
    "R06AE": "Piperazine derivatives",
    "R06AX": "Other antihistamines for systemic use",
    "S01AA": "Antibiotics (ophthalmological)",
    "S01AD": "Antivirals (ophthalmological)",
    "S01BA": "Corticosteroids, plain (ophthalmological)",
    "S01BC": "Antiinflammatory agents, non-steroids (ophthalmological)",
    "S01CA": "Corticosteroids and antiinfectives in combination (ophthalmological)",
    "S01EC": "Carbonic anhydrase inhibitors",
    "S01ED": "Beta blocking agents (ophthalmological)",
    "S01EE": "Prostaglandin analogues",
    "S01GX": "Other antiallergics (ophthalmological)",
    "S01XA": "Other ophthalmologicals",
    "S02AA": "Antiinfectives (otological)",
    "S02CA": "Corticosteroids and antiinfectives in combination (otological)",
    "S03CA": "Corticosteroids and antiinfectives in combination (eye and ear)",
    "V03AE": "Drugs for treatment of hyperkalemia and hyperphosphatemia",
    "V03AF": "Detoxifying agents for antineoplastic treatment",
    "V04CA": "Tests for diabetes",
}

# code -> (log risk ratio, -log10 p), placed to match the reference figure
FIXED_POINTS = {
    "A10BA": (2.23, 14.7),
    "A10BK": (2.60, 14.0),
    "C10AA": (0.92, 13.5),
    "A10AB": (1.47, 12.7),
    "A10AE": (2.31, 12.6),
    "C09AA": (0.68, 12.5),
    "A10BD": (2.25, 12.4),
    "B01AC": (0.74, 12.2),
    "C09CA": (1.18, 12.0),
    "A10BJ": (2.13, 11.9),
    "A10BH": (1.82, 10.5),
    "A10BB": (1.84, 9.8),
    "M05BA": (-0.80, 9.5),
    "N02AB": (-0.66, 7.4),
    "A11EA": (-0.49, 7.3),
    "N06DA": (-0.83, 7.2),
    "M05BX": (-0.97, 7.1),
    "A12AX": (-0.30, 7.1),
    "A11DA": (-0.45, 6.95),
    "N05AD": (-0.36, 6.6),
}

# (positive, negative, null) weights by anatomical group; cardiovascular leans positive
DEFAULT_DIRECTION_WEIGHTS = (0.50, 0.20, 0.30)
DIRECTION_WEIGHTS_BY_ANATOMICAL_GROUP = {"C": (0.80, 0.05, 0.15)}

CI_Z_SCORE = 1.96
CVD_COVERAGE = 0.6
CVD_MEAN_SHIFT = 0.25

# keeps sampled points below the fixed headline points (-log10 p of about 11.6)
MAX_SAMPLED_Z_SCORE = 7.0


def two_sided_p_value(z_score: float) -> float:
    return math.erfc(abs(z_score) / math.sqrt(2))


def sample_effect(rng: random.Random, atc_code: str) -> tuple[float, float]:
    weights = DIRECTION_WEIGHTS_BY_ANATOMICAL_GROUP.get(atc_code[0], DEFAULT_DIRECTION_WEIGHTS)
    direction = rng.choices(["positive", "negative", "null"], weights=weights)[0]

    if direction == "positive":
        log_risk_ratio = min(0.08 + rng.gammavariate(2.2, 0.17), 1.3)
        z_score = rng.uniform(2.0, 5.0) + 2.2 * log_risk_ratio + rng.gauss(0, 0.5)
    elif direction == "negative":
        log_risk_ratio = -min(0.12 + rng.gammavariate(2.0, 0.2), 1.05)
        z_score = rng.uniform(1.8, 4.6) + 0.6 * abs(log_risk_ratio)
    else:
        z_score = rng.uniform(0.0, 1.9)
        standard_error = rng.uniform(0.01, 0.22)
        sign = rng.choice([-1, 1])
        log_risk_ratio = sign * z_score * standard_error

    return log_risk_ratio, two_sided_p_value(min(z_score, MAX_SAMPLED_Z_SCORE))


def standard_error(log_risk_ratio: float, p_value: float) -> float:
    z_score = -NormalDist().inv_cdf(p_value / 2)
    return abs(log_risk_ratio) / z_score

METHODS = ("TMLE", "IPW")
ESTIMAND = "ATE"
MAX_RISK = 0.9

# (covariate, name, control mean, control sd); sd None marks a binary covariate, mean is then a fraction
COVARIATES = [
    ("age", "Age, years", 62.0, 11.5),
    ("bmi", "Body mass index, kg/m²", 29.4, 5.2),
    ("hba1c", "HbA1c, mmol/mol", 54.0, 13.0),
    ("egfr", "eGFR, mL/min/1.73 m²", 78.0, 19.0),
    ("systolic_bp", "Systolic blood pressure, mmHg", 136.0, 16.0),
    ("ldl", "LDL cholesterol, mmol/L", 2.6, 0.9),
    ("diabetes_duration", "Years since diabetes diagnosis", 7.5, 5.5),
    ("prior_admissions", "Hospital admissions, past 5 years", 1.8, 2.1),
    ("n_medications", "Distinct medications, past year", 6.4, 3.6),
    ("female", "Female", 0.46, None),
    ("hypertension", "Hypertension", 0.62, None),
    ("ischaemic_heart_disease", "Ischaemic heart disease", 0.18, None),
    ("heart_failure", "Heart failure", 0.07, None),
    ("myocardial_infarction", "Myocardial infarction", 0.06, None),
    ("stroke", "Stroke", 0.05, None),
    ("atrial_fibrillation", "Atrial fibrillation", 0.08, None),
    ("peripheral_artery_disease", "Peripheral artery disease", 0.04, None),
    ("chronic_kidney_disease", "Chronic kidney disease", 0.11, None),
    ("copd", "COPD", 0.09, None),
    ("asthma", "Asthma", 0.07, None),
    ("depression", "Depression", 0.12, None),
    ("anxiety", "Anxiety disorder", 0.08, None),
    ("obesity_diagnosis", "Obesity diagnosis", 0.21, None),
    ("retinopathy", "Diabetic retinopathy", 0.10, None),
    ("neuropathy", "Diabetic neuropathy", 0.08, None),
    ("sleep_apnoea", "Sleep apnoea", 0.06, None),
    ("cancer", "Cancer, past 5 years", 0.07, None),
    ("osteoarthritis", "Osteoarthritis", 0.15, None),
    ("smoking", "Smoking-related diagnosis", 0.19, None),
    ("alcohol_related_diagnosis", "Alcohol-related diagnosis", 0.03, None),
    ("metformin", "Metformin", 0.58, None),
    ("insulin", "Insulin", 0.17, None),
    ("sulfonylurea", "Sulfonylurea", 0.12, None),
    ("sglt2_inhibitor", "SGLT2 inhibitor", 0.14, None),
    ("dpp4_inhibitor", "DPP-4 inhibitor", 0.13, None),
    ("statin", "Statin", 0.55, None),
    ("ace_inhibitor_or_arb", "ACE inhibitor or ARB", 0.52, None),
    ("beta_blocker", "Beta blocker", 0.24, None),
    ("calcium_channel_blocker", "Calcium channel blocker", 0.22, None),
    ("diuretic", "Diuretic", 0.26, None),
    ("anticoagulant", "Anticoagulant", 0.09, None),
    ("antiplatelet", "Antiplatelet", 0.27, None),
    ("antidepressant", "Antidepressant", 0.14, None),
    ("opioid", "Opioid", 0.11, None),
]
IMBALANCE_SPREAD_BY_GROUP = {"main": 0.22, "cvd": 0.30}
CONTROL_SHIFT_AFTER_WEIGHTING = 0.3

# group -> arm -> (patients, beta alpha, beta beta)
PROPENSITY_ARMS = {
    "main": {"exposed": (8000, 4.0, 3.0), "control": (16000, 2.5, 4.5)},
    "cvd": {"exposed": (2200, 4.5, 2.8), "control": (3100, 2.8, 3.6)},
}
PROPENSITY_BINS = 20


def measure_rows(
    outcome: str,
    name: str,
    group: str,
    method: str,
    log_risk_ratio: float,
    log_risk_ratio_se: float,
    risk_control: float,
) -> list[dict]:
    risk_exposed = min(risk_control * math.exp(log_risk_ratio), MAX_RISK)
    risk_control = risk_exposed / math.exp(log_risk_ratio)
    z_score = log_risk_ratio / log_risk_ratio_se
    risk_difference = risk_exposed - risk_control
    risk_difference_se = (
        abs(risk_difference / z_score) if z_score else log_risk_ratio_se * risk_exposed
    )
    rows = []
    for measure, effect, std_err in (
        ("log_risk_ratio", log_risk_ratio, log_risk_ratio_se),
        ("risk_difference", risk_difference, risk_difference_se),
    ):
        half_width = CI_Z_SCORE * std_err
        rows.append(
            {
                "outcome": outcome,
                "outcome_name": name,
                "group": group,
                "method": method,
                "estimand": ESTIMAND,
                "measure": measure,
                "effect": round(effect, 4),
                "std_err": round(std_err, 4),
                "ci_low": round(effect - half_width, 4),
                "ci_high": round(effect + half_width, 4),
                "p_value": f"{two_sided_p_value(z_score):.4g}",
                "risk_exposed": round(risk_exposed, 4),
                "risk_control": round(risk_control, 4),
            }
        )
    return rows


def effect_rows(seed: int = 7) -> list[dict]:
    rng = random.Random(seed)
    group_rng = random.Random(seed + 1)
    method_rng = random.Random(seed + 2)
    rows = []
    for atc_code, name in ATC_NAMES.items():
        if atc_code in FIXED_POINTS:
            log_risk_ratio, negative_log10_p = FIXED_POINTS[atc_code]
            p_value = 10 ** (-negative_log10_p)
        else:
            log_risk_ratio, p_value = sample_effect(rng, atc_code)
        main_se = standard_error(log_risk_ratio, p_value)
        risk_control = group_rng.uniform(0.02, 0.25)
        estimates = {"main": (log_risk_ratio, main_se)}
        if group_rng.random() <= CVD_COVERAGE:
            estimates["cvd"] = (
                log_risk_ratio + group_rng.gauss(CVD_MEAN_SHIFT, 0.2),
                max(main_se * group_rng.uniform(1.8, 3.5), 0.05),
            )
        for group, (group_effect, group_se) in estimates.items():
            for method in METHODS:
                effect, std_err = group_effect, group_se
                if method == "IPW":
                    effect += method_rng.gauss(0, 0.5 * group_se)
                    std_err *= method_rng.uniform(1.1, 1.5)
                rows.extend(
                    measure_rows(atc_code, name, group, method, effect, std_err, risk_control)
                )
    return rows


def arm_stats(control_mean: float, control_sd: float | None, target_smd: float) -> dict:
    if control_sd is None:
        exposed_mean = min(
            max(control_mean + target_smd * math.sqrt(control_mean * (1 - control_mean)), 0.005),
            0.995,
        )
        exposed_sd = math.sqrt(exposed_mean * (1 - exposed_mean))
        control_sd = math.sqrt(control_mean * (1 - control_mean))
    else:
        exposed_mean = control_mean + target_smd * control_sd
        exposed_sd = control_sd
    pooled_sd = math.sqrt((exposed_sd**2 + control_sd**2) / 2)
    return {
        "mean_exposed": round(exposed_mean, 4),
        "mean_control": round(control_mean, 4),
        "sd_exposed": round(exposed_sd, 4),
        "sd_control": round(control_sd, 4),
        "smd": round((exposed_mean - control_mean) / pooled_sd, 4),
    }


def covariate_rows(seed: int = 11) -> list[dict]:
    rng = random.Random(seed)
    rows = []
    for group, spread in IMBALANCE_SPREAD_BY_GROUP.items():
        for covariate, name, control_mean, control_sd in COVARIATES:
            target_smd = rng.gauss(0, spread)
            imbalance_left = rng.uniform(0.02, 0.3)
            before = arm_stats(control_mean, control_sd, target_smd)
            shift = CONTROL_SHIFT_AFTER_WEIGHTING * (before["mean_exposed"] - control_mean)
            after = arm_stats(control_mean + shift, control_sd, target_smd * imbalance_left)
            rows.append(
                {
                    "covariate": covariate,
                    "covariate_name": name,
                    "group": group,
                    "type": "binary" if control_sd is None else "numeric",
                    **{f"{key}_before": value for key, value in before.items()},
                    **{f"{key}_after": value for key, value in after.items()},
                }
            )
    return rows


def propensity_rows(seed: int = 13) -> list[dict]:
    rng = random.Random(seed)
    rows = []
    for group, arms in PROPENSITY_ARMS.items():
        for arm, (patients, alpha, beta) in arms.items():
            counts = [0] * PROPENSITY_BINS
            weights = [0.0] * PROPENSITY_BINS
            for _ in range(patients):
                score = min(max(rng.betavariate(alpha, beta), 0.001), 0.999)
                bin_index = min(int(score * PROPENSITY_BINS), PROPENSITY_BINS - 1)
                counts[bin_index] += 1
                weights[bin_index] += 1 / score if arm == "exposed" else 1 / (1 - score)
            for bin_index in range(PROPENSITY_BINS):
                rows.append(
                    {
                        "group": group,
                        "arm": arm,
                        "bin_low": round(bin_index / PROPENSITY_BINS, 2),
                        "bin_high": round((bin_index + 1) / PROPENSITY_BINS, 2),
                        "count": counts[bin_index],
                        "weighted_count": round(weights[bin_index], 1),
                    }
                )
    return rows


def write_csv(file_name: str, rows: list[dict]) -> None:
    with open(DATA_DIR / file_name, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to data/{file_name}")


def main() -> None:
    write_csv("effects.csv", effect_rows())
    write_csv("covariates.csv", covariate_rows())
    write_csv("propensity_scores.csv", propensity_rows())


if __name__ == "__main__":
    main()
