import smtplib
import random
from datetime import datetime
day=datetime.now()
now=day.year
print(day.weekday())
print(day, now)

date_of_birth=datetime(year=2006,month=12,day=30)
print(date_of_birth)

# from pyexpat.errors import messages

mail='loksai@yahoo.com'
password='loksai30122006'
to='loksai3012@gmail.com'

connection=smtplib.SMTP('smtp.mail.yahoo.com')
# yahoo smtp.mail.yahoo.com

connection.starttls()

connection.login(user=mail,password=password)




if day.weekday()!=1:
    data=open('quotes.txt','r')
    quotes=data.readlines()
    print(random.choice(quotes))

    # print(quotes[0])


    connection.sendmail(from_addr=mail,
                        to_addrs=to,
                        msg=f'subjecthi\n\n {random.choice[quotes]}'
                        )

# connection.quit()