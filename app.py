from flask import Flask, request, jsonify
from flask_cors import CORS

import pandas as pd
import numpy as np

from sklearn.linear_model import LinearRegression

app = Flask(__name__)

CORS(app)


# CATEGORY FUNCTION

def categorize(text):

    text = str(text).lower()

    if "swiggy" in text or "zomato" in text:
        return "Food"

    elif "blinkit" in text or "zepto" in text:
        return "Groceries"

    elif "amazon" in text or "flipkart" in text:
        return "Shopping"

    elif "uber" in text or "ola" in text:
        return "Travel"

    elif "recharge" in text:
        return "Recharge"

    elif "money sent" in text:
        return "Transfer"

    else:
        return "Other"


@app.route('/upload', methods=['POST'])
def upload():

    try:

        file = request.files['file']

        # READ PAYTM SHEET

        df = pd.read_excel(
            file,
            sheet_name="Passbook Payment History"
        )

        # REMOVE SPACES

        df.columns = [str(c).strip() for c in df.columns]

        # USE CORRECT COLUMNS

        df['Date'] = pd.to_datetime(
            df['Date'],
            dayfirst=True,
            errors='coerce'
        )

        df['Description'] = df['Transaction Details']

        # REMOVE + AND -

        df['Amount'] = (
            df['Amount']
            .astype(str)
            .str.replace('+', '', regex=False)
            .str.replace('-', '', regex=False)
            .str.replace(',', '', regex=False)
        )

        df['Amount'] = pd.to_numeric(
            df['Amount'],
            errors='coerce'
        )

        # REMOVE EMPTY VALUES

        df = df.dropna(subset=['Amount'])

        # ONLY EXPENSES

        expense_df = df[
            df['Transaction Details']
            .astype(str)
            .str.contains(
                'Paid|sent',
                case=False,
                na=False
            )
        ]

        # CATEGORY

        expense_df['Category'] = expense_df[
            'Description'
        ].apply(categorize)

        # TOTAL EXPENSE

        total_expense = expense_df['Amount'].sum()

        # MONTHLY ANALYSIS

        monthly = expense_df.groupby(
            expense_df['Date'].dt.month
        )['Amount'].sum()

        months = np.array(
            range(len(monthly))
        ).reshape(-1, 1)

        amounts = monthly.values

        # ML MODEL

        model = LinearRegression()

        model.fit(months, amounts)

        prediction = model.predict(
            [[len(monthly)]]
        )[0]

        # TOP CATEGORY

        top_category = expense_df.groupby(
            'Category'
        )['Amount'].sum().idxmax()

        # TRANSACTION LIST

        transactions = []

        for _, row in expense_df.iterrows():

            transactions.append({

                "date": str(row['Date']).split(' ')[0],

                "description": str(row['Description']),

                "category": str(row['Category']),

                "amount": float(row['Amount'])

            })

        # SEND RESPONSE

        return jsonify({

            "total_expense": round(total_expense, 2),

            "prediction": round(prediction, 2),

            "top_category": top_category,

            "transactions": transactions

        })

    except Exception as e:

        print(e)

        return jsonify({

            "error": str(e)

        }), 500


if __name__ == '__main__':

    app.run(debug=True)