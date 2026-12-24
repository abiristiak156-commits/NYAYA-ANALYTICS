"""
Project: NYAYA-ANALYTICS (Empirical Gender-Justice Policy & WCRPA Statutory Auditor)
Empirical Research Source: Sadika Sultana (Dept. of Law & Justice, BAUET) - Natore Sadar Study
System Architecture & Implementation: Istiak Abir (Dept. of ICE, BAUET)
"""

class NyayaEmpiricalEngine:
    def get_chapter4_root_causes(self):
        """Chapter 4.6 & 4.7: বইয়ে উল্লিখিত ৯টি মূল কারণ ও ৫টি কাঠামোগত ফ্যাক্টর"""
        return {
            "nine_core_reasons": [
                "Lack of gender equality", "Lack of awareness about rights",
                "Poverty & low educational level", "Women's lower social position",
                "Socio-cultural restrictions", "Jealousy towards earning women (Employment Paradox)",
                "Polygamy", "Misinterpretation of religion", "Misapplication of religious belief"
            ],
            "structural_factors": {
                "cultural_normalization": "70% rural women normalize spousal abuse (UNFPA Survey)",
                "dowry_and_child_marriage": "Under-18 marriage & dowry demands",
                "institutional_apathy": "Dismissing domestic violence as 'private family matters'",
                "non_physical_gap": "Psychological & economic abuse largely unprosecuted"
            }
        }

    def audit_wcrpa_deadlines(self, days_elapsed, investigation_complete=True):
        """Chapter 6.2 & 6.4: WCRPA 2000 (Sec 18) ৬০+৩০ দিন তদন্ত ও ১৮০ দিন বিচার যাচাই"""
        if not investigation_complete and days_elapsed > 90:
            return "BREACH (Sec 18): Police investigation exceeded 60+30 days statutory limit!"
        if days_elapsed > 180:
            return f"BACKLOG ALERT: Case pending {days_elapsed} days (Exceeded 180-day Tribunal limit)"
        return f"ON TRACK: {180 - days_elapsed} days remaining within WCRPA 180-day mandate"

if __name__ == "__main__":
    engine = NyayaEmpiricalEngine()
    print("CHAPTER 4 FACTORS:", engine.get_chapter4_root_causes()["structural_factors"])
    print("WCRPA AUDIT:", engine.audit_wcrpa_deadlines(195, True))
