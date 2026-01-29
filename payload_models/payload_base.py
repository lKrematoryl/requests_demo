from datetime import date
from typing import Optional

from pydantic import BaseModel, Field

"""
This class defines the core structure of the expected payload for the requests and responses.
Implementation rules:
- Every field in a Base must be marked as Optional[type] = Field(default=None, alias="name of the parameter in 
API documentation")"
- Every nested part of payload must have it's own Base class, that inherits from BaseModel. This Base must be assigned 
as Optional[*RequiredBase*] type at required parent Base.
- Payload itself mustn't be set inside this class, but defined in a dedicated Payload class
"""


class AuthBaseRequest(BaseModel):
    username: Optional[str] = Field(default=None, alias="username")
    password: Optional[str] = Field(default=None, alias="password")


class AuthBaseResponse(BaseModel):
    token: Optional[str] = Field(default=None, alias="token")


class BookingDatesBase(BaseModel):
    checkin: Optional[date] = Field(default=None, alias='checkin')
    checkout: Optional[date] = Field(default=None, alias='checkout')


class _BookingBaseModel(BaseModel):
    first_name: Optional[str] = Field(default=None, alias="firstname")
    last_name: Optional[str] = Field(default=None, alias="lastname")
    total_price: Optional[int | float] = Field(default=None, alias="totalprice")
    deposit_paid: Optional[bool] = Field(default=None, alias="depositpaid")
    booking_dates: Optional[BookingDatesBase] = Field(default=None, alias="bookingdates")
    additional_needs: Optional[str] = Field(default=None, alias="additionalneeds")

    # This allows to initialize the model using EITHER first_name="Jim" OR firstname="Jim"
    model_config = {"populate_by_name": True}


class BookingBaseRequest(_BookingBaseModel):
    pass


class BookingBaseResponse(_BookingBaseModel):
    booking_id: Optional[int] = Field(default=None, alias="bookingid")

