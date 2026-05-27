import datetime
import json

class AIPersonalFinanceBudgeter:
    """
    An AI-driven personal finance rules engine designed to help IT professionals 
    and middle-class families track dynamic spending and prevent layout budget inflation.
    """
    def __init__(self, monthly_income: float):
        self.monthly_income = monthly_income
        # Smart threshold boundaries: 50% Essentials, 30% Savings, 20% Lifestyle
        self.allocation_limits = {
            "essentials": monthly_income * 0.50,
            "savings": monthly_income * 0.30,
            "lifestyle": monthly_income * 0.20
        }
        self.current_spending = {"essentials": 0.0, "savings": 0.0, "lifestyle": 0.0}

    def process_transaction(self, merchant: str, amount: float, raw_description: str) -> dict:
        """
        AI-based rule layer to semantically classify transactions and flag budget overruns.
        """
        desc_lower = raw_description.lower()
        
        # Semantic mapping logic based on standard daily life patterns
        if any(keyword in desc_lower for keyword in ["rent", "grocery", "electricity", "bill", "milk", "medicine"]):
            category = "essentials"
        elif any(keyword in desc_lower for keyword in ["mutual fund", "sip", "gold", "fd", "stock", "deposit"]):
            category = "savings"
        else:
            category = "lifestyle"  # Defaults to lifestyle (swiggy, Netflix, pub, Zomato etc.)

        # Update core spending ledger
        self.current_spending[category] += amount
        category_limit = self.allocation_limits[category]
        category_spent = self.current_spending[category]

        # Financial risk check logic
        is_breached = category_spent > category_limit
        risk_level = "🚨 CRITICAL BREACH" if is_breached else ("⚠️ WARNING" if category_spent >= (category_limit * 0.85) else "✅ SAFE")

        return {
            "transaction_date": str(datetime.date.today()),
            "merchant_node": merchant,
            "detected_category": category.upper(),
            "amount_processed": amount,
            "category_total_spent": category_spent,
            "category_remaining_budget": max(0.0, category_limit - category_spent),
            "spending_risk_assessment": risk_level
        }

# =====================================================================
# SIMULATED LIVE STREAM TESTING (DAILY RUN)
# =====================================================================
if __name__ == "__main__":
    # Simulating an average IT professional's baseline monthly salary setup
    it_employee_budgeter = AIPersonalFinanceBudgeter(monthly_income=60000.0)
    
    # Real-world dynamic mid-month transactions mix
    simulated_bank_sms_feed = [
        {"merchant": "Avenue Supermarts (DMart)", "amount": 4500.0, "desc": "Monthly grocery load and kitchen staples"},
        {"merchant": "Zerodha Broking", "amount": 15000.0, "desc": "Automated monthly SIP long-term equity stock investment"},
        {"merchant": "Swiggy / Zomato", "amount": 2500.0, "desc": "Weekend party dinner order with corporate peers"},
        {"merchant": "Local Pub / Theater", "amount": 11000.0, "desc": "Premium luxury movie outing and dinner lounge bills"}
    ]
    
    print("=== INITIALIZING AI PERSONAL FINANCE & BUDGETING ENGINE ===\n")
    for sms in simulated_bank_sms_feed:
        analysis = it_employee_budgeter.process_transaction(sms["merchant"], sms["amount"], sms["desc"])
        print(f"Merchant: {analysis['merchant_node']} | Spent: ₹{analysis['amount_processed']}")
        print(f"AI Category Classification: {analysis['detected_category']}")
        print(f"Risk Assessment Status: {analysis['spending_risk_assessment']}")
        print(f"Remaining Category Balance: ₹{analysis['category_remaining_budget']}")
        print("-" * 65)
