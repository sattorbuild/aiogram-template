from datetime import datetime

from tortoise import fields
from tortoise.models import Model

class BaseModel(Model):
    id: fields.Field[int] = fields.BigIntField(primary_key=True)
    created_at: fields.Field[datetime] = fields.DatetimeField(auto_now_add=True)
    updated_at: fields.Field[datetime] = fields.DatetimeField(auto_now=True)

    class Meta:
        abstract = True