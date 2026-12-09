from sqlalchemy import Column, String, Integer, Boolean, Numeric, JSON, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base
from decimal import Decimal


# Table 1
class UserModel(Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key = True, nullable = False)
    username = Column(String, nullable = False)
    password = Column(String, nullable = False)
    name = Column(String, unique = True, nullable = False)
    role = Column(String, nullable = False)
    created_at = Column(DateTime, default = datetime.now)

    landdevelopments = relationship("LandDevelopmentModel", back_populates = "user")
    partnertransactions = relationship("PartnerTransactionModel", back_populates = "user")
    audits = relationship("AuditModel", back_populates = "user")
    cropsales =relationship("CropSaleModel", back_populates = "user")
    cropexpenses =relationship("CropExpenseModel", back_populates = "user")

    # datetime.now() - date time of model executed
    # datetime.now - date time of object inserted

# this admin can create once
# Table 2
class FinancialYearModel(Base):
    __tablename__ = "financialyears"
    financial_year_id = Column(Integer, primary_key = True, nullable = False)
    year_name = Column(String, nullable = False)
    start_date = Column(DateTime, nullable = False)
    end_date = Column(DateTime, nullable = False)
    is_closed = Column(Boolean, default = False)

    cropexpenses = relationship("CropExpenseModel", back_populates = "financialyear")
    cropsales = relationship("CropSaleModel", back_populates = "financialyear")
    partnertransactions = relationship("PartnerTransactionModel", back_populates = "financialyear")

# this admin can only edit these, whenever new expense comes

# Table 3
class ExpenseCategoryModel(Base):
    __tablename__ = "expensecategorys"
    category_id = Column(Integer, primary_key = True, nullable = False)
    category_name = Column(String, nullable = False)
    expense_type = Column(String, nullable = False)
    owner_percentage = Column(Numeric(5,2), nullable = False)
    partner_percentage = Column(Numeric(5,2), nullable = False)
    is_active = Column(Boolean, default = True)

    cropexpenses = relationship("CropExpenseModel", back_populates = "expensecategory")
    landdevelopments = relationship("LandDevelopmentModel", back_populates = "expensecategory")

    """
    category_name	String	Fertilizer
    expense_type	String	crop / land_development"""

# Table 4

class CropExpenseModel(Base):
    __tablename__ = "cropexpenses"
    crop_expense_id = Column(Integer, primary_key = True)
    financial_year_id = Column(Integer, ForeignKey("financialyears.financial_year_id"), nullable = False)
    category_id = Column(Integer, ForeignKey("expensecategorys.category_id"), nullable = False)
    description = Column(String, nullable = False)
    expense_date = Column(DateTime, default = datetime.now)
    total_amount = Column(Numeric(12,2), nullable = False)
    owner_paid = Column(Numeric(12,2), nullable = False)
    partner_paid = Column(Numeric(12,2), nullable = False)
    owner_percentage = Column(Numeric(5,2), nullable = False)
    partner_percentage = Column(Numeric(5,2), nullable = False)
    created_by = Column(String, ForeignKey("users.name"), nullable = False)
    created_at = Column(DateTime, default = datetime.now)
    is_deleted = Column(Boolean, default = False)

    financialyear = relationship("FinancialYearModel", back_populates = "cropexpenses")
    expensecategory = relationship("ExpenseCategoryModel", back_populates = "cropexpenses")
    user = relationship("UserModel", back_populates = "cropexpenses")
# table 5

class CropSaleModel(Base):
    __tablename__ = "cropsales"
    crop_sale_id = Column(Integer, primary_key = True)
    financial_year_id = Column(Integer, ForeignKey("financialyears.financial_year_id"), nullable = False)
    crop_name = Column(String, nullable = False)
    sale_date = Column(DateTime, default = datetime.now)
    quantity = Column(Numeric(12,2), nullable = False)
    unit = Column(String, default = "Kg")
    total_amount = Column(Numeric(12,2), nullable = False)
    description = Column(String, nullable = False)
    created_by = Column(String, ForeignKey("users.name"), nullable = False)
    is_deleted = Column(Boolean, default = False)

    financialyear = relationship("FinancialYearModel", back_populates = "cropsales")
    user = relationship("UserModel", back_populates = "cropsales")

# Table 6
class LandDevelopmentModel(Base):
    __tablename__ = "landdevelopments"
    development_id = Column(Integer, primary_key = True)
    category_id = Column(Integer, ForeignKey("expensecategorys.category_id"), nullable = False)
    description = Column(String, nullable = False)
    expense_date = Column(DateTime, default = datetime.now)
    amount = Column(Numeric(12,2), nullable = False)
    created_by = Column(String, ForeignKey("users.name"), nullable = False)
    is_deleted = Column(Boolean, default = False)

    expensecategory = relationship("ExpenseCategoryModel", back_populates = "landdevelopments")
    user = relationship("UserModel", back_populates = "landdevelopments")

# Table 7
class PartnerTransactionModel(Base):
    __tablename__ = "partnertransactions"
    transaction_id = Column(Integer, primary_key = True)
    financial_year_id = Column(Integer, ForeignKey("financialyears.financial_year_id"), nullable = False)
    transaction_date = Column(DateTime, default = datetime.now)
    transaction_type = Column(String, nullable = False) #transaction_type	String	expense_adjustment
    amount = Column(Numeric(12,2), nullable = False)
    description = Column(String, nullable = False)
    created_by = Column(String, ForeignKey("users.name"), nullable = False)
    
    financialyear = relationship("FinancialYearModel", back_populates = "partnertransactions")
    user = relationship("UserModel", back_populates = "partnertransactions")

# Table 8

class AuditModel(Base):
    __tablename__ = "audits"
    audit_id = Column(Integer, primary_key = True)
    table_name = Column(String, nullable = False)
    record_id = Column(Integer, nullable = False)
    old_value = Column(JSON, nullable = False)
    new_value = Column(JSON, nullable = False)
    modified_by = Column(String, ForeignKey("users.name"), nullable = False)
    modified_at = Column(DateTime, default = datetime.now)

    user = relationship("UserModel", back_populates = "audits")
