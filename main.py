"""
Project: NYAYA-ANALYTICS | System Dev: Istiak Abir (ICE, BAUET)
Research Source: Sadika Sultana (Law & Justice, BAUET)
"""
from modules.empirical_legal_engine import NyayaEmpiricalEngine

if __name__ == "__main__":
    engine = NyayaEmpiricalEngine()
    print("9 CORE REASONS (CH.4):", engine.get_chapter4_root_causes()["nine_core_reasons"])
    print("WCRPA SEC.18 AUDIT (CH.6):", engine.audit_wcrpa_deadlines(195, True))
