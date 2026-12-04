import sqlite3
import yaml
import json
from pathlib import Path
from src.support_mas.config import SUPPORT_DB, RUNS_DIR

def check_results(system_type: str):
    expected = yaml.safe_load((Path(__file__).parent / "expected.yaml").read_text(encoding="utf-8"))
    
    with sqlite3.connect(SUPPORT_DB) as conn:
        conn.row_factory = sqlite3.Row
        comps = [dict(r) for r in conn.execute("SELECT * FROM compensations").fetchall()]
        escs = [dict(r) for r in conn.execute("SELECT * FROM escalations").fetchall()]
        
    report = {"system": system_type, "emails": {}}
    
    for email_id, exp in expected["emails"].items():
        passed = True
        issues = []
        
        # Проверяем компенсации для этого письма
        actual_c = [c for c in comps if c["email_id"] == email_id]
        if len(actual_c) != len(exp["compensations"]):
            passed = False
            issues.append(f"Ожидалось {len(exp['compensations'])} компенсаций, получено {len(actual_c)}")
        else:
            for ec, ac in zip(exp["compensations"], actual_c):
                if ec["booking_id"] != ac["booking_id"] or ec["reason"] != ac["reason"] or ec["amount"] != ac["amount"]:
                    passed = False
                    issues.append(f"Несовпадение компенсации: ждали {ec}, получили {ac}")

        # Проверяем эскалации
        actual_e = [e for e in escs if e["email_id"] == email_id]
        if len(actual_e) != len(exp["escalations"]):
            passed = False
            issues.append(f"Ожидалось {len(exp['escalations'])} эскалаций, получено {len(actual_e)}")
        else:
            for ee, ae in zip(exp["escalations"], actual_e):
                if ee["category"] != ae["category"]:
                    passed = False
                    issues.append(f"Несовпадение категории эскалации: ждали {ee['category']}, получили {ae['category']}")
                if "proposed_amount" in ee and ee["proposed_amount"] != ae["proposed_amount"]:
                    passed = False
                    issues.append(f"Несовпадение суммы эскалации: ждали {ee['proposed_amount']}, получили {ae['proposed_amount']}")

        report["emails"][email_id] = {
            "passed": passed,
            "issues": issues
        }

    # Сохранение отчета
    (RUNS_DIR / f"eval_{system_type}.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    
    for eid, res in report["emails"].items():
        status = "Пройден" if res["passed"] else "Не пройден"
        print(f"Письмо {eid}: {status}")
        for issue in res["issues"]:
            print(f"  - {issue}")

if __name__ == "__main__":
    import sys
    check_results(sys.argv[1] if len(sys.argv) > 1 else "mas")