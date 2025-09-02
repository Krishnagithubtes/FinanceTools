import math
import requests
from datetime import datetime, date
import json

class FinancialCalculations:
    @staticmethod
    def calculate_emi(principal, rate, tenure_months):
        """Calculate EMI for loan"""
        r = rate / 100 / 12
        n = tenure_months
        if r == 0:
            return principal / n
        emi = principal * r * (1 + r)**n / ((1 + r)**n - 1)
        return emi
    
    @staticmethod
    def calculate_rd_maturity(monthly_deposit, rate, tenure_months):
        """Calculate RD maturity amount"""
        r = rate / 100 / 12
        n = tenure_months
        if r == 0:
            return monthly_deposit * n
        maturity = monthly_deposit * (((1 + r)**n - 1) / r) * (1 + r)
        return maturity
    
    @staticmethod
    def calculate_fd_maturity(principal, rate, tenure_years):
        """Calculate FD maturity amount"""
        r = rate / 100
        t = tenure_years
        maturity = principal * (1 + r)**t
        return maturity
    
    @staticmethod
    def calculate_compound_interest(principal, rate, time, compound_frequency=1):
        """Calculate compound interest"""
        amount = principal * (1 + rate/100/compound_frequency)**(compound_frequency * time)
        return amount
    
    @staticmethod
    def calculate_sip_returns(monthly_investment, rate, tenure_months):
        """Calculate SIP returns"""
        r = rate / 100 / 12
        n = tenure_months
        if r == 0:
            return monthly_investment * n
        future_value = monthly_investment * (((1 + r)**n - 1) / r)
        return future_value

class CurrencyConverter:
    @staticmethod
    def get_exchange_rates():
        """Mock exchange rates - in production, use real API"""
        return {
            'USD': {'INR': 83.0, 'EUR': 0.85, 'GBP': 0.73, 'JPY': 110.0},
            'INR': {'USD': 0.012, 'EUR': 0.010, 'GBP': 0.009, 'JPY': 1.32},
            'EUR': {'USD': 1.18, 'INR': 98.0, 'GBP': 0.86, 'JPY': 129.0},
            'GBP': {'USD': 1.37, 'INR': 114.0, 'EUR': 1.16, 'JPY': 150.0},
            'JPY': {'USD': 0.009, 'INR': 0.76, 'EUR': 0.008, 'GBP': 0.007}
        }
    
    @staticmethod
    def convert(amount, from_currency, to_currency):
        """Convert currency"""
        rates = CurrencyConverter.get_exchange_rates()
        if from_currency == to_currency:
            return amount
        if from_currency in rates and to_currency in rates[from_currency]:
            return amount * rates[from_currency][to_currency]
        return None

class BankHolidays:
    @staticmethod
    def get_holidays_2024():
        """Get bank holidays for 2024"""
        return [
            {"date": "2024-01-26", "name": "Republic Day"},
            {"date": "2024-03-08", "name": "Holi"},
            {"date": "2024-03-29", "name": "Good Friday"},
            {"date": "2024-04-11", "name": "Eid ul-Fitr"},
            {"date": "2024-08-15", "name": "Independence Day"},
            {"date": "2024-10-02", "name": "Gandhi Jayanti"},
            {"date": "2024-10-31", "name": "Diwali"},
            {"date": "2024-12-25", "name": "Christmas Day"}
        ]
    
    @staticmethod
    def is_bank_holiday(check_date):
        """Check if given date is a bank holiday"""
        holidays = BankHolidays.get_holidays_2024()
        date_str = check_date.strftime("%Y-%m-%d")
        return any(holiday["date"] == date_str for holiday in holidays)

class CreditScoreInfo:
    @staticmethod
    def get_score_range_info():
        """Get credit score range information"""
        return {
            "ranges": [
                {"range": "300-579", "category": "Poor", "color": "red"},
                {"range": "580-669", "category": "Fair", "color": "orange"},
                {"range": "670-739", "category": "Good", "color": "yellow"},
                {"range": "740-799", "category": "Very Good", "color": "light_green"},
                {"range": "800-850", "category": "Excellent", "color": "green"}
            ],
            "tips": [
                "Pay all bills on time",
                "Keep credit utilization below 30%",
                "Don't close old credit accounts",
                "Monitor your credit report regularly",
                "Limit new credit inquiries",
                "Maintain a mix of credit types"
            ]
        }
    
    @staticmethod
    def get_score_benefits(score):
        """Get benefits based on credit score"""
        if score >= 800:
            return "Excellent: Best interest rates, premium credit cards, easy loan approvals"
        elif score >= 740:
            return "Very Good: Good interest rates, most credit cards, loan approvals"
        elif score >= 670:
            return "Good: Fair interest rates, standard credit cards, loan approvals"
        elif score >= 580:
            return "Fair: Higher interest rates, limited credit options"
        else:
            return "Poor: Very high interest rates, limited credit options"