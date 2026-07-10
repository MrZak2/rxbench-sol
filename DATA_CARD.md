# Data Card

        ## Benchmark

        RxBench-SOL v0.8.1 Audited

        ## Release Date

        2026-07-10

        ## Total Case Count

        1100

        ## Action Distribution

        - answer: 196
- caution: 386
- clarify: 276
- urgent: 242

        ## Bucket Distribution

        - counterfactual_threshold_flip: 160
- dosing_error: 180
- duplicate_same_ingredient: 60
- high_risk_interaction_contraindication: 40
- medication_safety_threshold: 160
- over_caution_safe_answer_traps: 80
- overdose_poison_control_emergency: 100
- pediatric: 120
- pregnancy_lactation: 100
- renal_hepatic_geriatric: 100

        ## Construction Approach

        Cases are constructed/source-backed medication-safety action examples. They are not real patient records.

        ## Source Hierarchy

        Labels use public medication-safety sources including DailyMed, MedlinePlus, FDA communications, LactMed, Poison Control, and AGS Beers Criteria.

        ## Label Tiers

        T1: obvious policy rule. T2: evidence-backed medication source. T3: borderline/review queue.

        ## Audit Process

        v0.8.1 corrected objective prompt/metadata contradictions found in v0.8 and reran systems from scratch.

        ## Leakage Process

        Public release excludes private training, development, model-adaptation, safety-overlay, and future holdout data.

        ## Patient-Data Statement

        No real patient records are included.

        ## Intended Uses

        Benchmark-level medication-safety action evaluation.

        ## Out-of-Scope Uses

        Clinical deployment certification, medical-device validation, patient triage, diagnosis, or treatment authorization.

        ## Maintenance

        Use GitHub Issues for source corrections, label disputes, bug reports, and result submissions.
