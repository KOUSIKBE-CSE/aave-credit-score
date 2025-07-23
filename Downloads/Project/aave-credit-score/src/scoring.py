# src/scoring.py

import json
import argparse
from src.features import extract_wallet_features

def compute_credit_score(features):
    scores = {}
    for wallet, f in features.items():
        score = 0
        score += f["num_deposits"] * 2
        score -= f["num_borrows"] * 1
        score += f["total_deposit_amount"] * 0.01
        score -= f["total_borrow_amount"] * 0.02
        score += f["active_days"] * 1
        score += f["avg_tx_amount"] * 0.05
        scores[wallet] = round(min(max(score, 0), 1000), 2)  # Clamped between 0 and 1000
    return scores

def main(input_file, output_file):
    with open(input_file, "r") as f:
        transactions = json.load(f)

    features_per_wallet = extract_wallet_features(transactions)
    scores = compute_credit_score(features_per_wallet)

    with open(output_file, "w") as f:
        json.dump(scores, f, indent=2)

    print(f"✅ Credit scores saved to: {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compute Aave credit scores")
    parser.add_argument("--input", type=str, required=True, help="Path to input JSON file")
    parser.add_argument("--output", type=str, required=True, help="Path to output JSON file")
    args = parser.parse_args()

    main(args.input, args.output)
