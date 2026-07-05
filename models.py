from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200) # ชื่อสินค้า
    price = models.IntegerField()           # ราคา
    description =  models.TextField()       # รายละเอียด

    def __str__(self):
        return self.name  # ของ Product คืนชื่อสินค้า
    
class Cart(models.Model):
    product  = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    
    def total_price(self):
        return self.product.price * self.quantity

    def __str__(self):
       return f"{self.product.name} x {self.quantity}"
    
    
 
