import sqlite3
import vcardmodel

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

print('全体')
sql = 'select fullname,lastname,firstname,organization,unit.name,workphone,shortworkphone,phone,cellphone,filter from address JOIN unit ON address.unitid = unit.id'
# print(sql)
cursor.execute(sql)
values = cursor.fetchall()
vcardmodel.vcard30work('address/全体(办公手机、办公座机).vcf', values)
vcardmodel.vcard30cell('address/全体(仅手机).vcf', values)
vcardmodel.vcard30home('address/全体(私人手机).vcf', values)
# vcardmodel.vcard30('address/全体(办公手机、办公座机、私人手机).vcf', values)
# vcardmodel.vcard21('s.vcf', values)

print('中层以上')
sql = 'select fullname,lastname,firstname,organization,unit.name,workphone,shortworkphone,phone,cellphone from address JOIN unit ON address.unitid = unit.id where filter>0'
# print(sql)
cursor.execute(sql)
values = cursor.fetchall()
# print(values)
# vcardmodel.vcard30work('address/中层以上(办公手机、办公座机).vcf', values)
vcardmodel.vcard30('address/中层以上(办公手机、办公座机、私人手机).vcf', values)
# vcardmodel.vcard21('s.vcf', values)

print('按部门')
cursor.execute('select id,name from unit where parentid = 1 order by id')
unit = cursor.fetchall()
for i in range(len(unit)):
    id = unit[i][0]
    name= unit[i][1]
    sql = 'select fullname,lastname,firstname,organization,unit.name,workphone,shortworkphone,phone,cellphone from address JOIN unit ON address.unitid = unit.id where  unitid = %i' % (id)
    # print(sql)
    cursor.execute(sql)
    values = cursor.fetchall()
    # print(type(values), values)
    vcardmodel.vcard30work('address/W'+str(i)+'.'+name+'(办公手机、办公座机).vcf', values)
    vcardmodel.vcard30('address/A'+str(i)+'.'+name+'(办公手机、办公座机、私人手机).vcf', values)
cursor.close
conn.close
