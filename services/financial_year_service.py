from repositories.financial_year_repo import FinancialYearRepository
from repositories.crop_expense_repo import CropExpenseRepository
from repositories.crop_sale_repo import CropSaleRepository
from repositories.partner_transaction_repo import PartnerTransactionRepository
from decimal import Decimal

class FinancialYearService():
    def __init__(self, db):
        self.db = db
        self.financial_year_repository = FinancialYearRepository(self.db)
        self.crop_expense_repository = CropExpenseRepository(self.db)
        self.crop_sale_repository = CropSaleRepository(self.db)
        self.partner_transaction_repository = PartnerTransactionRepository(self.db)

    def retrieve_financial_year(self, financial_year_id):
        return self.financial_year_repository.retrieve_financial_year(financial_year_id)

    def retrieve_all_financial_year(self):
        return self.financial_year_repository.retrieve_all_financial_year()

    def retrieve_financial_year_summary(self, financial_year_id):
        financial_year = self.financial_year_repository.retrieve_financial_year(financial_year_id)
        financial_year_name = financial_year.year_name

        total_expense = self.crop_expense_repository.retrieve_total_expense(financial_year_id)
        total_sale = self.crop_sale_repository.retrieve_total_sale(financial_year_id)
        net_profit = total_sale - total_expense
        owner_profit = net_profit * Decimal("0.50")
        partner_profit = owner_profit

        total_partner_balance = self.partner_transaction_repository.get_partner_balance(financial_year_id)
        total_owner_balance = 0
        if total_partner_balance < 0:
            total_partner_balance = abs(total_partner_balance)
        else:
            total_owner_balance = total_partner_balance
        

        financial_year_summary = {"financial_year_id" : financial_year_id, "financial_year" : financial_year_name,
                                  "total_sale" : total_sale, "total_expense" : total_expense, "net_profit" : net_profit,
                                  "owner_profit" : owner_profit, "partner_profit" : partner_profit, "partner_need_to_pay_owner": total_partner_balance,
                                  "owner_need_to_pay_owner" : total_owner_balance}
        return financial_year_summary

    def create_financial_year(self, year_name, start_date, end_date):
        return self.financial_year_repository.create_financial_year(year_name, start_date, end_date)

    def update_financial_year(self, financial_year_id):
        return self.financial_year_repository.update_financial_year(financial_year_id)

    def remove_financial_year(self, financial_year_id):
        return self.financial_year_repository.remove_financial_year(financial_year_id)