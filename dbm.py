import sqlite3
import xlsxwriter

checkexcelfile = 'C:\\Users\\jiming\\Desktop\\[2020address.xlsx]'
conn = sqlite3.connect('database.db')
cursor = conn.cursor()
cursor.execute('select sqlite_version()')
values = cursor.fetchall()
cursor.execute('select address.id,fullname,lastname,firstname,organization,unit.name,workphone,phone,cellphone,filter from address JOIN unit ON address.unitid = unit.id order by filter desc,unitid,address.id')
values = cursor.fetchall()
# cursor.execute('UPDATE address SET id = id+1')
cursor.close
conn.commit
conn.close
# print(values)

# 创建工作簿
workbook = xlsxwriter.Workbook('address.xlsx')
# 设置单元格样式
headformat = workbook.add_format({'bold':True,'align': 'center','valign': 'vcenter','border': 1})
contentformat = workbook.add_format({'valign': 'vcenter','border': 1})
massageformat = workbook.add_format({'align': 'center','valign': 'vcenter','color':'red','border': 1})

# 创建工作表
worksheet = workbook.add_worksheet('Address')
# 设置默认行高
worksheet.set_default_row(20)
# 设置列宽
worksheet.set_column(0,0,8)
worksheet.set_column(1,1,25)
worksheet.set_column(2,2,10)
worksheet.set_column(3,3,5)
worksheet.set_column(4,4,8)
worksheet.set_column(5,5,15)
worksheet.set_column(6,6,15)
worksheet.set_column(7,7,15)
worksheet.set_column(8,8,8)
worksheet.set_column(9,9,12)
worksheet.set_column(10,10,15)
worksheet.set_column(11,11,6)
worksheet.set_column(12,12,3)
worksheet.set_column(13,13,15)
worksheet.set_column(14,14,6)
worksheet.set_column(15,15,3)
worksheet.set_column(16,16,15)
worksheet.set_column(17,17,6)
worksheet.set_column(18,18,3)
# 设置表头
worksheet.write(0,0,'序号',headformat)
worksheet.write(0,1,'部门',headformat)
worksheet.write(0,2,'姓名',headformat)
worksheet.write(0,3,'姓',headformat)
worksheet.write(0,4,'名',headformat)
worksheet.write(0,5,'办公手机',headformat)
worksheet.write(0,6,'办公座机',headformat)
worksheet.write(0,7,'私人手机',headformat)
worksheet.write(0,8,'标记',headformat)
worksheet.write(0,9,'重名check',headformat)
worksheet.merge_range(0,10,0,12,'办公手机check',headformat)
worksheet.merge_range(0,13,0,15,'办公座机check',headformat)
worksheet.merge_range(0,16,0,18,'私人手机check',headformat)
rowno=1
for row in values:
    # print(row)
    
    worksheet.write(rowno,0,row[0],contentformat)
    worksheet.write(rowno,1,row[5],contentformat)
    worksheet.write(rowno,2,row[1],contentformat)
    worksheet.write(rowno,3,row[2],contentformat)
    worksheet.write(rowno,4,row[3],contentformat)
    worksheet.write(rowno,5,row[6],contentformat)
    worksheet.write(rowno,6,row[7],contentformat)
    worksheet.write(rowno,7,row[8],contentformat)
    worksheet.write(rowno,8,row[9],contentformat)
    worksheet.write(rowno,9,'=COUNTIF(C:C,C%i)' % (rowno+1),massageformat)
    worksheet.write(rowno,10,'=TEXT(VLOOKUP(C%i,\'%sSheet1\'!$C:$G,3,FALSE),0)' % (rowno+1,checkexcelfile),massageformat)
    worksheet.write(rowno,11,'=IF(F%i=K%i,"ok","error")' % (rowno+1,rowno+1),massageformat)
    worksheet.write(rowno,12,'=COUNTIF(F:F,F%i)' % (rowno+1),massageformat)
    worksheet.write(rowno,13,'=TEXT(VLOOKUP(C%i,\'C:/Users/jiming/Desktop/[2020address.xlsx]Sheet1\'!$C:$G,5,FALSE),0)' % (rowno+1),massageformat)
    worksheet.write(rowno,14,'=IF(G%i=N%i,"ok","error")' % (rowno+1,rowno+1),massageformat)
    worksheet.write(rowno,15,'=COUNTIF(G:G,G%i)' % (rowno+1),massageformat)
    worksheet.write(rowno,16,'=TEXT(VLOOKUP(C%i,\'C:/Users/jiming/Desktop/[2020address.xlsx]Sheet1\'!$C:$G,4,FALSE),0)' % (rowno+1),massageformat)
    worksheet.write(rowno,17,'=IF(H%i=Q%i,"ok","error")' % (rowno+1,rowno+1),massageformat)
    worksheet.write(rowno,18,'=COUNTIF(H:H,H%i)' % (rowno+1),massageformat)

    rowno = rowno + 1
workbook.close()

