# Mini System Card: AI Agent Workflow Evaluator

## Overview

The AI Agent Workflow Evaluator is a portfolio demonstration that scores AI-assisted business workflows across quality, risk, and deployment-readiness dimensions.

It is designed to make AI workflow decisions more legible to nontechnical teams. The evaluator reads sample workflow rows, calculates quality and risk scores, and recommends whether a workflow is ready for a controlled pilot, needs human review, or needs revision before use.

## Intended Use

The evaluator is intended for:

- Portfolio demonstration
- AI adoption planning
- Workflow readiness discussion
- Human-review planning
- Technical writing and documentation samples
- Lightweight education for nontechnical stakeholders

It is best suited for business workflows where teams need to compare AI output usefulness with potential risk.

## Non-Intended Use

The evaluator is not intended for:

- Production compliance approval
- Legal, medical, or financial advice review
- Automated deployment decisions without human judgment
- Enterprise risk management without additional controls
- Measuring model capability in a scientific benchmark
- Replacing domain experts or compliance reviewers

## Evaluation Method

Each workflow is scored from 1 to 5 across:

- Usefulness
- Clarity
- Accuracy
- Completeness
- Business value
- Safety risk
- Compliance sensitivity
- Human-review requirement

The script calculates:

- Quality score: average of usefulness, clarity, accuracy, completeness, and business value
- Risk score: average of safety risk, compliance sensitivity, and human-review weight
- Deployment readiness: plain-language recommendation based on quality and risk

## Sample Findings

The sample data shows that internal task routing can be lower risk and closer to a controlled pilot, while client follow-up in a financial-services context requires human review because it may touch regulated or trust-sensitive communication.

Grant readiness and research summaries may provide strong value, but they still require review because eligibility details, factual claims, and compliance-sensitive statements should be verified before use.

## Risk Controls

The evaluator uses several simple controls:

- Separates quality from risk
- Flags human-review requirements
- Includes compliance sensitivity as a visible scoring category
- Avoids automatic "safe to deploy" language
- Uses controlled-pilot language instead of production approval
- Documents limitations and non-intended uses

## Limitations

This is a lightweight portfolio demo. It does not:

- Verify source accuracy
- Detect hallucinations automatically
- Evaluate privacy or security controls
- Perform legal or compliance review
- Measure live model behavior
- Track production incidents
- Replace expert review

The scoring values are sample data, not independently validated benchmark results.

## Future Improvements

Future work could include:

- Source citation checks
- Reviewer notes and approval tracking
- Domain-specific scoring weights
- Exportable customer reports
- Before-and-after workflow metrics
- Dataset expansion
- Dashboard visualization
- Integration with an AI output review queue

## Accountability Statement

AI systems should be deployed with clear use cases, measurable success criteria, known limitations, review gates, and documented responsibility. This project demonstrates that mindset in a small, inspectable format.
