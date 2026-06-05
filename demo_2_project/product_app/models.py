from django.db import models

# Create your models here.
class ProductDataModel(models.Model):
    status_choices=[
        ('Available','Available'),
        ('Out of Stock','Out of Stock')
        
    ]

    name = models.CharField(max_length=200,null=True)
    category = models.CharField(max_length=200,null=True)
    price = models.PositiveIntegerField()
    qty = models.PositiveIntegerField()
    image = models.ImageField(upload_to="Media/Product",null=True)
    status = models.CharField(choices=status_choices,max_length=50) 
    created_at=models.DateTimeField(auto_now_add=True)