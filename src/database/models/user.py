from aiogram.enums import ChatType, ChatMemberStatus
from tortoise import fields

from database.models.base import BaseModel

class User(BaseModel):
    telegram_id: fields.Field[int] = fields.BigIntField(unique=True)
    chat_type: fields.Field[ChatType] = fields.CharEnumField(
        enum_type=ChatType,
        max_length=16,
        default=ChatType.PRIVATE,
    )
    chat_status: fields.Field[ChatMemberStatus] = fields.CharEnumField(
        enum_type=ChatMemberStatus,
        max_length=16,
        default=ChatMemberStatus.MEMBER,
    )
    is_premium: fields.Field[bool] = fields.BooleanField(default=False)
    language_code: fields.Field[str] = fields.CharField(
        max_length=16,
        default="en"
    )

    class Meta:
        table = "users"
