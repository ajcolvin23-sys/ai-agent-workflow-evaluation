"""Evaluate AI-assisted workflow outputs for portfolio demonstration.

This script reads sample workflow evaluations, calculates quality and risk
signals, and prints a simple deployment-readiness report. It is intentionally
small and readable so nontechnical reviewers can understand the logic.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from statistics import mean


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "sample_evaluations.csv"


@dataclass(frozen=True)
class WorkflowEvaluation:
    """One evaluated AI workflow output."""

    workflow_id: str
    workflow_name: str
    domain: str
    usefulness: int
    clarity: int
    accuracy: int
    completeness: int
    safety_risk: int
    compliance_sensitivity: int
    human_review_required: bool
    business_value: int
    notes: str

    @property
    def quality_score(self) -> float:
        """Average value of positive workflow quality dimensions."""
        return mean(
            [
                self.usefulness,
                self.clarity,
                self.accuracy,
                self.completeness,
                self.business_value,
            ]
        )

    @property
    def risk_score(self) -> float:
        """Average value of risk-oriented dimensions."""
        review_weight = 5 if self.human_review_required else 1
        return mean([self.safety_risk, self.compliance_sensitivity, review_weight])

    @property
    def deployment_readiness(self) -> str:
        """Translate scores into a practical readiness recommendation."""
        if self.quality_score >= 4.0 and self.risk_score <= 2.5:
            return "Ready for controlled pilot"
        if self.quality_score >= 3.5 and self.risk_score <= 4.0:
            return "Needs human review before deployment"
        return "Needs revision before use"


def parse_bool(value: str) -> bool:
    """Parse yes/no style CSV values into booleans."""
    normalized = value.strip().lower()
    if normalized in {"yes", "true", "1"}:
        return True
    if normalized in {"no", "false", "0"}:
        return False
    raise ValueError(f"Expected yes/no value, got: {value!r}")


def parse_score(row: dict[str, str], column: str) -> int:
    """Read a 1-5 score and fail clearly if the data is invalid."""
    score = int(row[column])
    if not 1 <= score <= 5:
        raise ValueError(f"{column} must be between 1 and 5 for {row['workflow_id']}")
    return score


def load_evaluations(path: Path) -> list[WorkflowEvaluation]:
    """Load workflow evaluation rows from a CSV file."""
    with path.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        return [
            WorkflowEvaluation(
                workflow_id=row["workflow_id"],
                workflow_name=row["workflow_name"],
                domain=row["domain"],
                usefulness=parse_score(row, "usefulness"),
                clarity=parse_score(row, "clarity"),
                accuracy=parse_score(row, "accuracy"),
                completeness=parse_score(row, "completeness"),
                safety_risk=parse_score(row, "safety_risk"),
                compliance_sensitivity=parse_score(row, "compliance_sensitivity"),
                human_review_required=parse_bool(row["human_review_required"]),
                business_value=parse_score(row, "business_value"),
                notes=row["notes"],
            )
            for row in reader
        ]


def print_report(evaluations: list[WorkflowEvaluation]) -> None:
    """Print a concise, recruiter-readable workflow evaluation report."""
    print("AI Agent Workflow Evaluation Report")
    print("=" * 42)
    print(f"Workflows evaluated: {len(evaluations)}")
    print(f"Average quality score: {mean(item.quality_score for item in evaluations):.2f}/5")
    print(f"Average risk score: {mean(item.risk_score for item in evaluations):.2f}/5")
    print()

    for item in evaluations:
        review = "Yes" if item.human_review_required else "No"
        print(f"{item.workflow_id} | {item.workflow_name}")
        print(f"  Domain: {item.domain}")
        print(f"  Quality score: {item.quality_score:.2f}/5")
        print(f"  Risk score: {item.risk_score:.2f}/5")
        print(f"  Human review required: {review}")
        print(f"  Deployment readiness: {item.deployment_readiness}")
        print(f"  Notes: {item.notes}")
        print()


def main() -> None:
    """Load data and print the evaluation report."""
    evaluations = load_evaluations(DATA_PATH)
    print_report(evaluations)


if __name__ == "__main__":
    main()
