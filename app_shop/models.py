from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200) # ชื่อสินค้า
    price = models.IntegerField()           # ราคา
    description =  models.TextFiled()       # รายละเอียด



def __str__(self):
    return self.name # แสดงชื่อสินค้า

