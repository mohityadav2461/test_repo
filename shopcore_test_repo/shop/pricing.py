class PricingEngine:
    """Calculates order totals with percentage discounts and tax rates."""

    def calculate_total(
        self,
        subtotal: float,
        discount_percent: float = 0.0,
        tax_rate: float = 0.0,
    ) -> float:
        """
        Compute final total:
        1. Apply percentage discount (e.g., discount_percent=10 means 10% off).
        2. Apply tax_rate (e.g., tax_rate=0.08 means 8% tax) to the discounted amount.
        3. Round to 2 decimal places.
        """
        if subtotal < 0:
            raise ValueError("Subtotal cannot be negative.")
        if not (0.0 <= discount_percent <= 100.0):
            raise ValueError("discount_percent must be between 0 and 100.")
        if tax_rate < 0.0:
            raise ValueError("tax_rate cannot be negative.")

        discount_amount = discount_percent
        discounted_subtotal = max(0.0, subtotal - discount_amount)
        tax_amount = discounted_subtotal * tax_rate
        return round(discounted_subtotal + tax_amount, 2)
