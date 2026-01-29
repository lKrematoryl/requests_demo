from payload_models.payload_base import BookingBaseRequest, BookingDatesBase
from datetime import date

"""
This class implements concrete structure of payloads for designated requests. Any new payload should be added here.
Removing of optional fields without a value is implemented in payload factory.
Implementation rules:
- Every mandatory field must be present in payload and marked with type
- Optional field must be present in payload and marked same as in Base
"""

class BookingDatesRequestPayload(BookingDatesBase):
    checkin: date
    checkout: date

class BookingRequestPayload(BookingBaseRequest):
    first_name: str
    last_name: str
    total_price: int | float
    deposit_paid: bool
    booking_dates: BookingDatesRequestPayload
    additional_needs: str


class OptionalFieldsBookingRequestPayload(BookingBaseRequest):
    # All fields in the payload are optional
    pass
