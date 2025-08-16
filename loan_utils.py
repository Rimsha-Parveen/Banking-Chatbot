def calculate_emi(principal, annual_rate, years):
    try:
        monthly_rate = (annual_rate / 100) / 12
        n = int(years * 12)

        if monthly_rate == 0:  # Zero interest loan
            emi = principal / n
        else:
            emi = principal * monthly_rate * ((1 + monthly_rate) ** n) / (((1 + monthly_rate) ** n) - 1)
        
        return round(emi, 2)
    except Exception as e:
        return f"Error calculating EMI: {str(e)}"


def check_loan_eligibility(monthly_income, credit_score):
    try:
        return monthly_income >= 25000 and credit_score >= 650
    except Exception as e:
        return f"Error checking eligibility: {str(e)}"
