"""测试"""
import vobject

with open("iCloudvCard.vcf", "r", encoding="utf-8") as f:
    for vcard in vobject.readComponents(f, ignoreUnreadable=True):
        # print(vcard)
        print(vcard.serialize())
        print(vcard.name)
        # print(vcard.serialize())
