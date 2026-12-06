from sqlalchemy import Column, String, Integer, Decimal, JSON, DateTime, ForeignKey
from datetime import datetime
from database import Base


# Table 1
class UserModel(Base):
    __table__ = "users"
    user_id = Column(Integer, primary_key = True, nullable = False)
    username = Column(String, nullable = False)
    password = Column(String, nullable = False)
    name = Column(String, nullable = False)
    role = Column(String, nullable = False)
    created_at = Column(DateTime, default = datetime.now())

# this admin can create once
# Table 2
class FinancialYearModel(Base):
    __table__ = "financialyears"
    financial_year_id = Column(Integer, primary_key = True, nullable = False)
    year_name = Column(String, nullable = False)
    start_date = Column(DateTime, nullable = False)
    end_date = Column(DateTime, nullable = False)
    is_closed = Column(Boolean, default = False)

# this admin can only edit these, whenever new expense comes

# Table 3
class ExpenseCategoryModel(Base):
    __table__ = "expensecategory"
    category_id = Column(Integer, primary_key = True, nullable = False)
    category_name = Column(String, nullable = False)
    expense_type = Column(String, nullable = False)
    owner_percentage = Column(Decimal, nullable = False)
    partner_percentage = Column(Decimal, nullable = False)
    is_active = Column(Boolean, nullable = False)

    """
    category_name	String	Fertilizer
    expense_type	String	crop / land_development"""

# Table 4

class CropExpenseModel(Base):
    __table__ = "cropexpenses"
    crop_expense_id = Column(Integer, primary_key = True)
    financial_year_id = Column(Integer, ForeignKey(FinancialYear.financial_year_id), nullable = False)
    category_id = Column(Integer, ForeignKey(ExpenseCategory.category_id), nullable = False)
    description = Column(String, nullable = False)
    expense_date = Column(DateTime, default = datetime.now())
    total_amount = Column(Decimal, nullable = False)
    owner_paid = Column(Decimal, nullable = False)
    partner_paid = Column(Decimal, nullable = False)
    owner_percentage = Column(Decimal, nullable = False)
    partner_percentage = Column(Decimal, nullable = False)
    created_by = Column(String, ForeignKey(User.name), nullable = False)
    created_at = Column(DateTime, default = datetime.now())
    is_deleted = Column(Boolean, nullable = False)

# table 5

class CropSaleModel(Base):
    __table__ = "cropsales"
    crop_sale_id = Column(Integer, primary_key = True)
    financial_year_id = Column(Integer, ForeignKey(FinancialYear.financial_year_id), nullable = False)
    crop_name = Column(String, nullable = False)
    sale_date = Column(DateTime, default = datetime.now())
    quantity = Column(Decimal, nullable = False)
    unit = Column(String, default = "Kg")
    total_amount = Column(Decimal, nullable = False)
    description = Column(String, nullable = False)
    created_by = Column(String, ForeignKey(User.name), nullable = False)
    is_deleted = Column(Boolean, nullable = False)

# Table 6
class LandDevelopmentModel(Base):
    __table__ = "landdevelopments"
    development_id = Column(Integer, primary_key = True)
    category_id = Column(Integer, ForeignKey(ExpenseCategory.category_id), nullable = False)
    description = Column(String, nullable = False)
    expense_date = Column(DateTime, default = datetime.now())
    amount = Column(Decimal, nullable = False)
    created_by = Column(String, ForeignKey(User.name), nullable = False)
    is_deleted = Column(Boolean, nullable = False)

# Table 7
class PartnerTransactionModel(Base):
    __table__ = "partnertransactions"
    transaction_id = Column(Integer, primary_key = True)
    financial_year_id = Column(Integer, ForeignKey(FinancialYear.financial_year_id), nullable = False)
    transaction_date = Column(DateTime, default = datetime.now())
    transaction_type = Column(String, nullable = False) #transaction_type	String	expense_adjustment
    amount = Column(Decimal, nullable = False)
    description = Column(String, nullable = False)
    created_by = Column(String, ForeignKey(User.name), nullable = False)

# Table 8

class AuditModel(Base):
    __table__ = "audits"
    audit_id = Column(Integer, primary_key = True)
    table_name = Column(String, nullable = False)
    record_id = Column(Integer, nullable = False)
    old_value = Column(JSON, nullable = False)
    new_value = Column(JSON, nullable = False)
    modified_by = Column(String, ForeignKey(User.name), nullable = False)
    modified_at = Column(DateTime, default = datetime.now())
