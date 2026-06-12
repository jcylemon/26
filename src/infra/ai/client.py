"""
NOTE:
A simplified expense analysis module is currently used.

This implementation is intentionally lightweight and is not designed for production-grade ML usage. The goal is to demonstrate the integration layer and business workflow rather than achieve high model accuracy or full-scale training.

The architecture is designed in a way that allows replacing the current AIClient implementation with either a local ML model or an external LLM service without affecting the business logic or API contracts.

This approach reflects a practical engineering decision focused on maintainability, flexibility, and separation of concerns rather than optimizing for academic scoring or model complexity.
"""


class AIClient:
    def analyze_expenses(self, total: float) -> dict:
        if total < 500:
            level = "low"
            recommendation = "Expenses are within normal range"
        elif total < 2000:
            level = "medium"
            recommendation = "Monitor your spending habits"
        else:
            level = "high"
            recommendation = "Consider reducing non-essential purchases"

        return {
            "expenses_level": level,
            "recommendation": recommendation,
        }


ai_client = AIClient()
