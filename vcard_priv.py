import sqlite3
import vcardmodel

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

print('全部')
sql = 'select fullname,lastname,firstname,organization,unit.name,workphone,shortworkphone,phone,cellphone,filter from address JOIN unit ON address.unitid = unit.id'
# print(sql)
cursor.execute(sql)
values = cursor.fetchall()
print(values)
vcardmodel.vcard30cell('全体(仅手机).vcf', values)
# vcardmodel.vcard30('address/全体(办公手机、办公座机、私人手机).vcf', values)
# vcardmodel.vcard21('s.vcf', values)

cursor.close
conn.close
