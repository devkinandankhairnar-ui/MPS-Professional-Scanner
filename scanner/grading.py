class ScannerGrading:

    def get_grade(self, score):

        if score >= 95:
            return "A+"

        elif score >= 90:
            return "A"

        elif score >= 80:
            return "B+"

        elif score >= 70:
            return "B"

        elif score >= 60:
            return "C"

        else:
            return "FAIL"