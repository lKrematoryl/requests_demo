from payload_models.auth_payload.auth_request_payload import AuthRequestPayload
from payload_models.auth_payload.auth_response_payload import AuthResponsePayload
from payload_models.booking_payload.booking_request_payload import BookingRequestPayload, BookingDatesRequestPayload
from payload_models.booking_payload.booking_response_payload import GetBookingResponsePayload, \
    CreateBookingResponsePayload, PartialUpdateBookingResponsePayload
from src.payload_factories.auth_factory import AuthPayloadFactory
from src.payload_factories.booking_payload_factory import BookingPayloadFactory

"""
This file represents registry implementation. 
All schemas/payloads for all domains and related requests/responses must be accessible only via single access point,
which is a schema/payload registry.
For extension add related domain and register it in SchemaRegistry/PayloadRegistry class. 
Access in test cases is granted via pytest fixture injection.
"""

class _AuthDomain:
    """
    Namespace for Auth domain objects
    """
    request = AuthRequestPayload
    response = AuthResponsePayload


class _BookingRequestSchemas:
    """
    Holds all booking requests related payloads
    """
    default = BookingRequestPayload
    dates = BookingDatesRequestPayload


class _BookingResponseSchemas:
    """
    Holds all booking responses related payloads
    """
    get = GetBookingResponsePayload
    create = CreateBookingResponsePayload
    partial_update = PartialUpdateBookingResponsePayload


class _BookingDomain:
    """
    Namespace for Booking domain objects
    """
    request = _BookingRequestSchemas
    response = _BookingResponseSchemas


class SchemaRegistry:
    """
    Central access point for schemas.
    Any new schema registry domain must be added here for extension.
    Usage: self.schema.booking.request.default
    """
    auth = _AuthDomain
    booking = _BookingDomain

class PayloadRegistry:
    """
    Central access point for payloads.
    Any new payload registry domain must be added here for extension.
    Usage: self.schema.booking.request.default
    """
    auth = AuthPayloadFactory
    booking = BookingPayloadFactory
