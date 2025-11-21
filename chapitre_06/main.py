import csv
import sqlite3
from CustomerDAO import CustomerDAO

def main_import():

    with sqlite3.connect("chapitre_06/customers.db") as con:
        cur = con.cursor()
        sql_insert = """INSERT INTO customers_tbl(first_name,last_name,email,gender,ip_address)
        VALUES(?,?,?,?,?)"""
        with open('chapitre_06/MOCK_DATA.csv') as f:
            reader = csv.DictReader(f)
            for row in reader:
                del row['id']
                the_values = list(row.values())
                cur.execute(sql_insert,the_values)
                
            
def main():
    dao = CustomerDAO('chapitre_06/customers.db')
    customers = dao.find_all()
    # customers = list(dao.find_all())
    # c1 = next(customers)
    # print(c1)
    for customer in customers:
        print(customer.first_name)
    
    c = dao.find_by_id(2)
    print(c)
if __name__=='__main__':
    main()
