from datetime import date

from payload_models.payload_base import BookingDatesBase, BookingBaseRequest

"""
This class implements concrete structure of payloads for designated responses. Any new payload should be added here.
Removing of optional fields without a value is implemented in payload factory.
Implementation rules:
- Every mandatory field must be present in payload and marked with type
- Optional field must be present in payload and marked same as in Base
"""


class _BookingDatesResponsePayload(BookingDatesBase):
    checkin: date
    checkout: date


class _BookingResponseSection(BookingBaseRequest):
    first_name: str
    last_name: str
    total_price: int | float
    deposit_paid: bool
    booking_dates: _BookingDatesResponsePayload
    additional_needs: str


class GetBookingResponsePayload(_BookingResponseSection):
    pass


class CreateBookingResponsePayload(_BookingResponseSection):
    booking_id: int
    booking: _BookingResponseSection


class PartialUpdateBookingResponsePayload(_BookingResponseSection):
    # All fields in the payload are optional
    pass
