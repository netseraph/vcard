import sqlite3
import vcardmodel

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

sql = 'select fullname,cellphone from address'
# print(sql)
cursor.execute(sql)
values = cursor.fetchall()
for p in values:
    vcard_filename = 'FeaturePhone/'+(p[0])+'.vcf'
    #print(vcard_filename)
    #print([p])
    vcardmodel.vcard21feature(vcard_filename,[p])
cursor.close
conn.close
