# Variables and imports used in the challenge
import pandas as pd

amount_mortgage = 10000
monthly_payment = 375
extra_payment = 500
interest_rate = 0.005

csv_data = {
    "Month": [],
    "Interest": [],
    "Due": [],
    "Due + Interest": [],
    "To Pay": []
}

# Function to calculate amortization
def calculate_amortization(amount_mortgage, monthly_payment, extra_payment, interest_rate, csv_data):
    month = 1
    while amount_mortgage > 0:
        monthly_interest = amount_mortgage * interest_rate
        due_plus_interest = amount_mortgage + monthly_interest

        payment_this_month = monthly_payment + extra_payment if month % 12 == 0 else monthly_payment
        payment_this_month = min(payment_this_month, due_plus_interest)

        csv_data["Month"].append(month)
        csv_data["Interest"].append(monthly_interest)
        csv_data["Due"].append(amount_mortgage)
        csv_data["Due + Interest"].append(due_plus_interest)
        csv_data["To Pay"].append(payment_this_month)

        print("Month ", month, ", Interest ", round(monthly_interest, 2),
              ", due: ", round(amount_mortgage, 2),
              ", due + interest ", round(due_plus_interest, 2),
              ", to pay ", round(payment_this_month, 2), sep="")

        amount_mortgage = due_plus_interest - payment_this_month
        month += 1

    return csv_data

# Function to export CSV
def export_csv(data, filename):
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False, float_format="%.2f")

# Execution
export_csv(calculate_amortization(amount_mortgage, monthly_payment, extra_payment, interest_rate, csv_data), "mortgage.csv")