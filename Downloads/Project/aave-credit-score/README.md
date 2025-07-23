# 💳 Aave V2 Wallet Credit Scoring System

## 📌 Objective
This project computes a **credit score (0–1000)** for each Ethereum wallet interacting with the **Aave V2 protocol**, based solely on its historical transaction behavior. It is designed to reward responsible actions (e.g., repaying loans) and penalize risky or bot-like behavior (e.g., frequent liquidations).

Supported actions include:
- `deposit`
- `borrow`
- `repay`
- `redeemUnderlying`
- `liquidationCall`

---

## 🧭 Architecture & Flow

1. **Input**:  
   A JSON file (`user_transactions.json`) with 100,000+ raw Aave V2 transaction records.

2. **Processing**:
   - Group transactions by wallet address.
   - Extract relevant behavioral features per wallet.
   - Apply rule-based logic to compute a score.

3. **Output**:  
   A JSON file mapping each wallet to its computed score:
   ```json
   {
     "0x123...abc": 720.5,
     "0x456...def": 435.8
   }
````

---

## 📊 Feature Engineering (Per Wallet)

| Feature            | Description                             |
| ------------------ | --------------------------------------- |
| `total_deposits`   | Total amount deposited                  |
| `total_borrows`    | Total amount borrowed                   |
| `total_repays`     | Total amount repaid                     |
| `repay_ratio`      | Ratio of repaid to borrowed amount      |
| `num_liquidations` | Number of liquidation events            |
| `unique_actions`   | Count of distinct transaction types     |
| `active_days`      | Days between first and last transaction |

---

## 🧠 Scoring Logic

The final score is a **weighted sum of normalized features**:

* ✅ Good behaviors:

  * Higher deposits
  * Consistent repayments (repay ratio)
  * Diversity of actions
  * Longer activity span

* ❌ Bad behaviors:

  * Liquidation events
  * High borrow without repay
  * Single-type interaction (e.g., only borrowing)

Weights and thresholds are defined in `src/features.py`.

---

## 🛠 Run Instructions

1. ✅ Install dependencies:

```bash
pip install -r requirements.txt
```

2. 🚀 Run the scoring script:

```bash
python src/scoring.py --input data/user_transactions.json --output outputs/wallet_scores.json
```

---

## 📁 Project Structure

```
aave-credit-score/
├── data/
│   └── user_transactions.json       # Raw input data
├── outputs/
│   └── wallet_scores.json           # Final output with scores
├── src/
│   ├── features.py                  # Feature engineering & scoring logic
│   ├── scoring.py                   # CLI entry point
│   └── __init__.py
├── requirements.txt
└── README.md
```

---

## ✅ Requirements

* Python 3.7+
* `pandas`
* `numpy`
* `tqdm`

---

## 👨‍💻 Author

Developed for internship evaluation purposes.
Built with ❤️ by Kousik D