import sqlite3
from Customer import Customer

class CustomerDAO:

    def __init__(self,db_file) -> None:
        self.__con = sqlite3.connect(db_file)

    def find_all_old(self):
        customers = []
        sql="SELECT id,first_name,last_name,email,gender,ip_address FROM customers_tbl"
        cur = self.__con.cursor()
        rs = cur.execute(sql)

        for row in rs:
            c = Customer(*row)
            customers.append(c)


        return customers

    def find_all(self):
        
        sql="SELECT id,first_name,last_name,email,gender,ip_address FROM customers_tbl"
        cur = self.__con.cursor()
        rs = cur.execute(sql)

        for row in rs:
            c = Customer(*row)
            yield c

    def find_by_id(self,id):
        
        sql="SELECT id,first_name,last_name,email,gender,ip_address FROM customers_tbl WHERE id = ?"
        cur = self.__con.cursor()
        rs = cur.execute(sql,[id])
        row = next(rs)
        c = Customer(*row)
        return c





