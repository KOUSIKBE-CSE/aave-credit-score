from collections import defaultdict
from datetime import datetime

def extract_wallet_features(transactions):
    features = defaultdict(lambda: {
        "num_deposits": 0,
        "num_borrows": 0,
        "total_deposit_amount": 0,
        "total_borrow_amount": 0,
        "tx_amounts": [],
        "days_active": set(),
    })

    for tx in transactions:
        try:
            wallet = tx.get("user")
            action = tx.get("action") or tx.get("tx_type")
            amount = float(tx.get("amount", 0))

            timestamp_raw = tx.get("timestamp")
            if isinstance(timestamp_raw, str):
                timestamp = datetime.fromisoformat(timestamp_raw).timestamp()
            else:
                timestamp = float(timestamp_raw)

            date = datetime.utcfromtimestamp(timestamp).date()
            features[wallet]["days_active"].add(date)

            if action == "deposit":
                features[wallet]["num_deposits"] += 1
                features[wallet]["total_deposit_amount"] += amount
                features[wallet]["tx_amounts"].append(amount)

            elif action == "borrow":
                features[wallet]["num_borrows"] += 1
                features[wallet]["total_borrow_amount"] += amount
                features[wallet]["tx_amounts"].append(amount)

            elif action in {"repay", "redeemunderlying", "liquidationcall"}:
                features[wallet]["tx_amounts"].append(amount)

        except Exception as e:
            print(f"⚠️ Skipping malformed transaction: {tx}")

    # Finalize features
    final_features = {}
    for wallet, data in features.items():
        txs = data["tx_amounts"]
        avg_tx = sum(txs) / len(txs) if txs else 0
        final_features[wallet] = {
            "num_deposits": data["num_deposits"],
            "num_borrows": data["num_borrows"],
            "total_deposit_amount": round(data["total_deposit_amount"], 2),
            "total_borrow_amount": round(data["total_borrow_amount"], 2),
            "active_days": len(data["days_active"]),
            "avg_tx_amount": round(avg_tx, 2)
        }

    return final_features
