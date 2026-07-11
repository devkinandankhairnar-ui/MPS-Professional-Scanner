"""
Candidate Grade
Sprint-06F
"""

from dataclasses import dataclass


@dataclass
class CandidateGradeResult:

    grade: str
    recommendation: str


class CandidateGrade:

    @staticmethod
    def calculate(score: int) -> CandidateGradeResult:

        if score >= 90:

            return CandidateGradeResult(
                "A+",
                "STRONG BUY",
            )

        elif score >= 80:

            return CandidateGradeResult(
                "A",
                "BUY",
            )

        elif score >= 70:

            return CandidateGradeResult(
                "B",
                "WATCH",
            )

        elif score >= 60:

            return CandidateGradeResult(
                "C",
                "MONITOR",
            )

        else:

            return CandidateGradeResult(
                "D",
                "REJECT",
            )