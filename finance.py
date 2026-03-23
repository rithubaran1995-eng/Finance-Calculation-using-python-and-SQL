import mysql.connector  # type: ignore
db=mysql.connector.connect(host='127.0.0.1',user='root',password='rithu2005')
cursor=db.cursor()
cursor.execute('create database if not exists finance')
cursor.execute('use finance')
cursor.execute('create table if not exists fin_track(id INT PRIMARY KEY auto_increment,date DATE NOT NULL,description VARCHAR(255),amount INT,amount_type VARCHAR(10))')
print("1 - Insert data\n2 - View data\n3 - Update data\n4 - Delete data\n5 - Income" \
"\n6 - Outcome\n7 - Balance\n8 - Monthly balance\n9 - Exit")
def show():
    show=cursor.fetchall()
    for i in show:
        print(i)
while True:
    n=int(input('Enter the operation: '))
    if n==1:
        no_of_op=int(input('Enter no_of_operation: '))
        for i in range(0,no_of_op):
            #id=int(input('Enter the id: '))
            date=input('Enter date: ')
            description=input('Description: ')
            amount=int(input('Enter amount: '))
            amount_type=input('Enter type (income/expense): ')
            data='Insert into fin_track (date,description,amount,amount_type) values(%s,%s,%s,%s)'
            cursor.execute(data,(date,description,amount,amount_type))
            db.commit()

    elif n==2:
        cursor.execute('Select id, date, amount_type, description, amount from fin_track')
        show()

    elif n==3:
        old_date=input('Enter date of transaction to update: ')
        old_desc=input('Enter description of transaction to update: ')
        old_amount=int(input('Enter current amount: '))
        new_amount=int(input('Enter new amount to update: '))
        update='update fin_track set amount=%s where date=%s and description=%s and amount=%s limit 1'
        cursor.execute(update,(new_amount,old_date,old_desc,old_amount))
        db.commit()

    elif n==4:
        date=input('Enter date to delete: ')
        desc=input('Enter description to delete: ')
        amount=int(input('Enter amount to delete: '))
        delete='delete from fin_track where date=%s and description=%s and amount=%s limit 1'
        cursor.execute(delete,(date,desc,amount))
        db.commit()

    elif n==5:
        cursor.execute('''select sum(amount) from fin_track where amount>0''')
        show()

    elif n==6:
        cursor.execute('''select sum(amount) from fin_track where amount<0''')
        show()

    elif n==7:
        cursor.execute('select sum(amount) from fin_track')
        show()

    elif n==8:
        cursor.execute('select month(date), sum(amount), amount_type from fin_track group by month(date), amount_type')
        show()

    elif n==9:
        break