import csv
import json
import xml.etree.ElementTree as ET
from pathlib import Path
import yaml
from database.database import get_connection

OUT_DIR = Path(__file__).resolve().parents[2] / "out"

def fetch_transactions_nested() -> list[dict]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT t.transaction_id, t.amount, t.description, t.created_at,
               c.category_id, c.name, c.type, c.budget_limit,
               u.user_id, u.name, u.role
        FROM transactions t
        JOIN categories c ON t.category_id = c.category_id
        JOIN users u ON t.user_id = u.user_id
    """)
    rows = cur.fetchall()
    conn.close()

    return [
        {
            "transaction_id": r[0],
            "amount": r[1],
            "description": r[2],
            "created_at": r[3],
            "category": {"category_id": r[4], "name": r[5], "type": r[6], "budget_limit": r[7]},
            "user": {"user_id": r[8], "name": r[9], "role": r[10]},
        }
        for r in rows
    ]

def export_all_formats():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    data = fetch_transactions_nested()

    with open(OUT_DIR / "data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    with open(OUT_DIR / "data.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["transaction_id", "amount", "description", "created_at", "category_name", "category_type", "user_name"])
        for item in data:
            w.writerow([item["transaction_id"], item["amount"], item["description"], item["created_at"],
                        item["category"]["name"], item["category"]["type"], item["user"]["name"]])

    root = ET.Element("transactions")
    for item in data:
        tx = ET.SubElement(root, "transaction")
        for k in ["transaction_id", "amount", "description", "created_at"]:
            ET.SubElement(tx, k).text = str(item[k] or "")
        cat = ET.SubElement(tx, "category")
        for k, v in item["category"].items():
            ET.SubElement(cat, k).text = str(v)
        usr = ET.SubElement(tx, "user")
        for k, v in item["user"].items():
            ET.SubElement(usr, k).text = str(v)
    ET.ElementTree(root).write(OUT_DIR / "data.xml", encoding="utf-8", xml_declaration=True)

    with open(OUT_DIR / "data.yaml", "w", encoding="utf-8") as f:
        yaml.dump(data, f, allow_unicode=True, sort_keys=False)
