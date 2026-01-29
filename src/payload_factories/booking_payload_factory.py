from faker import Faker

from payload_models.booking_payload.booking_request_payload import BookingRequestPayload, \
    OptionalFieldsBookingRequestPayload, BookingDatesRequestPayload
from .base_factory import PayloadFactoryBase

fake = Faker()


class BookingPayloadFactory(PayloadFactoryBase):
    """
    This class is a factory that is designed to create payloads for booking requests
    Every new booking payload must be implemented here
    """

    @classmethod
    def valid(cls) -> BookingRequestPayload:
        """
        Generates a valid payload for a booking request.
        :return: valid payload with random values
        """
        defaults = {
            "first_name": fake.first_name(),
            "last_name": fake.last_name(),
            "total_price": fake.random_int(100, 500),
            "deposit_paid": True,
            "booking_dates": {
                "checkin": str(fake.date_this_year()),
                "checkout": str(fake.date_this_year())
            },
            "additional_needs": "None"
        }

        return BookingRequestPayload(**{**defaults})

    @classmethod
    def corrupt(cls, **overrides) -> BookingRequestPayload:
        """
        Generates a payload for a corrupted booking request. Can be overridden with custom values.
        :param overrides: payload or dict to override default values
        :return: corrupt payload with incorrect values or types of values
        """
        valid_data = cls.valid().model_dump(by_alias=True)

        default_corruption = {"totalprice": "string_instead_of_integer",
                              "depositpaid": "not_a_boolean",
                              "firstname": ""}
        final_payload_data = valid_data | default_corruption |overrides

        return BookingRequestPayload.model_construct(**final_payload_data)

    @classmethod
    def none_values(cls) -> OptionalFieldsBookingRequestPayload:
        """
        Generates payload based on OptionalFieldsBookingRequestPayload model.
        :return: payload with None values
        """
        return OptionalFieldsBookingRequestPayload()

    @classmethod
    def empty_values(cls) -> BookingRequestPayload:
        """
        Generates a payload with empty strings, zeros, and False values.
        Uses .model_construct() to bypass Pydantic validation (e.g., forcing "" into a Date field).
        :return: payload with empty strings, zeros, and False values
        """
        empty_dates = BookingDatesRequestPayload.model_construct(checkin="", checkout="")

        defaults = {
            "first_name": "",
            "last_name": "",
            "total_price": 0,
            "deposit_paid": False,
            "booking_dates": empty_dates,
            "additional_needs": ""
        }

        return BookingRequestPayload.model_construct(**defaults)

    @classmethod
    def custom(cls, **overrides) -> BookingRequestPayload:
        """
        Generates a payload based on provided custom values. If no custom values provided returns valid payload
        without None values
        :param overrides: custom data for payload
        :return: with custom data or valid payload
        """
        payload_data: dict = cls.valid().model_dump(by_alias=True)
        payload_data.update(overrides)

        return BookingRequestPayload.model_construct(**payload_data)
