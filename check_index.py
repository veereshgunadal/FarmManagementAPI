from database import engine
from sqlalchemy import text

# all customer
print(" ---------------------           User Table      ----------------------")
with engine.connect() as connection:
    result = connection.execute(
        text("SELECT * FROM users")
    )
    for row in result:
        print(row)

# all accounts
print(" ---------------------           Expense Category Table      ----------------------")
with engine.connect() as connection:
    result = connection.execute(
        text("SELECT * FROM expensecategorys")
    )
    for row in result:
        print(row)

# all transaction
print(" ---------------------           Crop Expense Table      ----------------------")
with engine.connect() as connection:
    result = connection.execute(
        text("SELECT * FROM cropexpenses")
    )
    for row in result:
        print(row)

# all transaction
print(" ---------------------           Partner Expense Table      ----------------------")
with engine.connect() as connection:
    result = connection.execute(
        text("SELECT * FROM partnertransactions")
    )
    for row in result:
        print(row)

# all transaction
print(" ---------------------           Crop Sale Table      ----------------------")
with engine.connect() as connection:
    result = connection.execute(
        text("SELECT * FROM cropsales")
    )
    for row in result:
        print(row)

# all transaction
print(" ---------------------           land development Table      ----------------------")
with engine.connect() as connection:
    result = connection.execute(
        text("SELECT * FROM landdevelopments")
    )
    for row in result:
        print(row)

# query to check foreign key - PRAGMA foreign_key_list(cropexpenses);
""" to delete rows from table 
with engine.connect() as connection:
    connection.execute(text("DELETE FROM alembic_version"))
    connection.commit()

update column value
with engine.connect() as connection:
    connection.execute(text("UPDATE partnertransactions set amount = -500 where transaction_id =1"))
    connection.commit()

with engine.connect() as connection:
    result = connection.execute(
        text("SELECT * FROM alembic_version")
    )
    for row in result:
        print(row)
"""

"""
with engine.connect() as connection:
    result = connection.execute(
        text("PRAGMA index_list('customers')")
    )
    for row in result:
        print(row)

with engine.connect() as connection:
    result = connection.execute(
        text("PRAGMA index_info('ix_customers_email')")
    )
    for row in result:
        print(row)

from database import engine
from sqlalchemy import text

with engine.connect() as connection:
    result = connection.execute(
        text("PRAGMA table_info('customers')")
    )
    for row in result:
        print(row)
"""