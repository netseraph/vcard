def vcard30(filename, infolist):
    '''
    所有电话
    '''
    with open(filename, 'w', encoding='utf-8') as vcardfile:
        for i in infolist:
            vcardfile.write('BEGIN:VCARD\n')
            vcardfile.write('VERSION:3.0\n')
            vcardfile.write('FN:%s\n' % (i[0]))
            vcardfile.write('N:%s;%s\n' % (i[1], i[2]))
            vcardfile.write('ORG:%s;%s\n' % (i[3], i[4]))
            vcardfile.write('TEL;TYPE=pref,work,cell:+86%s\n' % (i[5]))
            # vcardfile.write('TEL;TYPE=work,cell:%s\n' % (i[6]))
            vcardfile.write('TEL;TYPE=work:(0951)%s\n' % (i[7]))
            vcardfile.write('TEL;TYPE=cell:+86%s\n' % (i[8]))
            vcardfile.write('END:VCARD\n')


def vcard30cell(filename, infolist):
    '''
    移动电话
    '''
    with open(filename, 'w', encoding='utf-8') as vcardfile:
        for i in infolist:
            vcardfile.write('BEGIN:VCARD\n')
            vcardfile.write('VERSION:3.0\n')
            vcardfile.write('FN:%s\n' % (i[0]))
            vcardfile.write('N:%s;%s\n' % (i[1], i[2]))
            vcardfile.write('ORG:%s;%s\n' % (i[3], i[4]))
            vcardfile.write('TEL;TYPE=pref,work,cell:+86%s\n' % (i[5]))
            vcardfile.write('TEL;TYPE=cell:+86%s\n' % (i[8]))
            vcardfile.write('END:VCARD\n')


def vcard30work(filename, infolist):
    '''
    办公电话
    '''
    with open(filename, 'w', encoding='utf-8') as vcardfile:
        for i in infolist:
            vcardfile.write('BEGIN:VCARD\n')
            vcardfile.write('VERSION:3.0\n')
            vcardfile.write('FN:%s\n' % (i[0]))
            vcardfile.write('N:%s;%s\n' % (i[1], i[2]))
            vcardfile.write('ORG:%s;%s\n' % (i[3], i[4]))
            vcardfile.write('TEL;TYPE=work,pref,cell:+86%s\n' % (i[5]))
            # vcardfile.write('TEL;TYPE=work,cell:%s\n' % (i[6]))
            vcardfile.write('TEL;TYPE=work:(0951)%s\n' % (i[7]))
            vcardfile.write('END:VCARD\n')


def vcard30home(filename, infolist):
    '''
    私人移动电话
    '''
    with open(filename, 'w', encoding='utf-8') as vcardfile:
        for i in infolist:
            vcardfile.write('BEGIN:VCARD\n')
            vcardfile.write('VERSION:3.0\n')
            vcardfile.write('FN:%s\n' % (i[0]))
            vcardfile.write('N:%s;%s\n' % (i[1], i[2]))
            vcardfile.write('ORG:%s;%s\n' % (i[3], i[4]))
            vcardfile.write('TEL;TYPE=pref,cell:+86%s\n' % (i[8]))
            vcardfile.write('END:VCARD\n')


def vcard21(filename, infolist):
    with open(filename, 'w', encoding='utf-8') as vcardfile:
        for i in infolist:
            vcardfile.write('BEGIN:VCARD\n')
            vcardfile.write('VERSION:2.1\n')
            vcardfile.write('FN:%s\n' % (i[0]))
            vcardfile.write('N:%s;%s\n' % (i[1], i[2]))
            vcardfile.write('ORG:%s;%s\n' % (i[3], i[4]))
            vcardfile.write('TEL;CELL;VOICE:+86%s\n' % (i[8]))
            vcardfile.write('END:VCARD\n')


def vcard21feature(filename, infolist):
    with open(filename, 'w', encoding='utf-8') as vcardfile:
        for i in infolist:
            vcardfile.write('BEGIN:VCARD\n')
            vcardfile.write('VERSION:2.1\n')
            vcardfile.write('FN:%s\n' % (i[0]))
            vcardfile.write('TEL;CELL;VOICE:+86%s\n' % (i[1]))
            vcardfile.write('END:VCARD\n')


if __name__ == '__main__':
    vcard21('test21.vcf', [('Ji Ming', 'Ji', 'Ming', 'NEPDI',
                            'Safe,Technology,Quality', '19995070046', '60046', '8616860', '13909501930')])
    vcard30('test30.vcf', [('Ji Ming', 'Ji', 'Ming', 'NEPDI',
                            'Safe,Technology,Quality', '19995070046', '60046', '8616860', '13909501930')])
    vcard30('测试30.vcf', [('纪明', '纪', '明', '宁夏回族自治区电力设计院有限公司',
                          '安全技术质量部', '19995070046', '60046', '8616860', '13909501930')])
    vcard21('测试21.vcf', [('纪明', '纪', '明', '宁夏回族自治区电力设计院有限公司',
                          '安全技术质量部', '19995070046', '60046', '8616860', '13909501930')])
