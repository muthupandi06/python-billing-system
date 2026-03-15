import sqlite3
import datetime
from tabulate import tabulate as tbl

from tabulate import tabulate as tbl
bill_time=datetime.datetime.now()

class Shop:
	def __init__(self,base_file):
		self.con=sqlite3.connect(base_file)
		self.cur=self.con.cursor()
		
		qry="""
		CREATE TABLE IF NOT EXISTS record(bill INTEGER PRIMARY KEY AUTOINCREMENT,date TEXT,time TEXT,item TEXT,qty INTEGER,price INTEGER,total INTEGER);
		"""
		self.cur.execute(qry)
		
	def takeBill(self,bill_lists):
		qry="INSERT INTO record (date,time,item,qty,price,total) values(?,?,?,?,?,?);"
		
		self.date = bill_time.strftime("%Y-%m-%d")
		self.time = bill_time.strftime("%H:%M:%S")
		self.total_bill=0
		
		for item in bill_lists:
			
			self.cur.execute(qry,(self.date,self.time,item[0],item[1],item[2],item[1]*item[2]))
			self.con.commit()
			self.total_bill+=item[1]*item[2]
			
		count=1
		print_bill=[]
		
		for item in bill_lists:
			print_bill.append([count,item[0],item[1],item[2],item[1]*item[2]])
			count+=1
			
		print()	
		print(tbl(print_bill,headers=["NO","PRODUCTS","QUANTITY","PRICE","AMOUNT"]))
		print(f"------------- TOTAL AMOUNT: {self.total_bill} ---------------")
		print()
		
	def billRange(self,timing):

	    s_date = timing[0]
	    s_time = timing[1]
	    e_date = timing[2]
	    e_time = timing[3]
	
	    qry = """
	    SELECT * FROM record
	    WHERE (date >= ? AND date <= ?)
	    AND (time >= ? AND time <= ?);
	    """
	
	    self.rec = self.cur.execute(qry,(s_date,e_date,s_time,e_time))
	    data = self.rec.fetchall()
	
	    if data:
	        print()
	        print(tbl(data,headers=["BILL No","DATE","TIME","PRODUCTS","QUANTITY","PRICE","AMOUNT"]))
	        print()
	    else:
	        print("No records found in this range.")
			
	def showRecords(self):
		qry="SELECT * FROM record;"
		self.rec=self.cur.execute(qry)
		print(tbl(self.rec.fetchall(),headers=["BILL No","DATE","TIME","PRODUCTS","QUANTITY","PRICE","AMOUNT"]))
		
	def todayRecords(self):
	    date = bill_time.strftime("%Y-%m-%d")
	
	    qry = "SELECT sum(total) FROM record WHERE date=?;"
	    self.rec = self.cur.execute(qry,(date,))
	    total = self.rec.fetchone()[0]
	
	    if total:
	        print(f"\nToday's Total Sales: {total}\n")
	    else:
	        print("\nNo sales today.\n")
		
menu="""
1.print bill.
2.particular date/time selling.
3.All selling records.
4.Total sells.
"""
def main():
	cus=Shop("bill_record.db")
	while True:	
		print(menu)
		
		choice=int(input("Enter a input: "))
		
		if choice==1:
			item_list=[]
			while True:
				print("\nProduct is required to continue the purchase.")
				item=input("\nEnter a product: ")
				
				if item:
					qty=int(input("Enter a Quantity: "))
					price=int(input("Enter a price: "))
					item_list.append([item,qty,price])
					
				else:	
					cus.takeBill(item_list)
					break
				
		elif choice==2:
			print("\nEnter a date")
			date=input("Year-Month-Day: ")
			
			print("\nEnter a time")
			time=input("Hour-Mintue-Second: ")
			
			cus.billRange([date,time])
			
		elif choice==3:
			cus.showRecords()
			
		elif choice==4:
			cus.todayRecords()
			
		else:
			quit()

if __name__=='__main__':
	main()		
	