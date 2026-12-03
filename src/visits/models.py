from django.db import models

class PageVisit(models.Model):
    #db->table
    # id->hidden->primary->autofield
    path = models.TextField(blank=True, null=True) 
    timestamp = models.DateTimeField(auto_now_add=True)
