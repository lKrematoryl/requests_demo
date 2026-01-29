from typing import TYPE_CHECKING

from requests import Response

from payload_models.booking_payload.booking_request_payload import BookingRequestPayload

if TYPE_CHECKING:
    from src.clients.base_client import ApiClient


class BookingClient:
    """
    Client interface for managing Booking API interactions.

    This class encapsulates all HTTP operations related to the '/booking' endpoint,
    handling request construction, payload serialization, and parameter filtering.
    It relies on a shared `ApiClient` session for network communication.

    Attributes:
        session (ApiClient): The authenticated session wrapper used for making requests.
    """
    def __init__(self, session: "ApiClient"):
        self.session = session

    def get_bookings_id(self, payload: BookingRequestPayload = None) -> Response:
        """
        Retrieves a list of existing booking IDs, optionally filtered by specific criteria.

        This method takes a rich `BookingRequestPayload` object and intelligently
        transforms it into the specific query parameters required by the GET request.
        It handles flattening nested date objects and filtering out unsupported fields.

        Args:
            payload (BookingRequestPayload, optional): A model containing filter criteria (e.g., firstname,
            checkin dates). If None, all existing bookings IDs are retrieved. Defaults to None.

        Returns:
            Response: The HTTP response containing a list of booking IDs.
        """
        params = {}
        if payload:
            data = payload.model_dump(by_alias=True, exclude_none=True)

            flat_data: dict = data | data.get("bookingdates", {})

            allowed = {"firstname", "lastname", "checkin", "checkout"}
            params = {k: flat_data[k] for k in flat_data.keys() & allowed}

        return self.session.get('booking', params=params)

    def get_booking(self, booking_id: int | str) -> Response:
        """
        Retrieves the full details of a specific booking.

        Args:
            booking_id (int | str): The unique identifier of the booking to retrieve.

        Returns:
            Response: The HTTP response containing the full booking JSON object.
        """
        return self.session.get(f'booking/{str(booking_id)}')

    def create_booking(self, payload: BookingRequestPayload) -> Response:
        """
        Creates a new booking using the provided strict payload.

        Args:
            payload (BookingRequestPayload): The strict data model containing all
                mandatory fields required to create a booking.

        Returns:
            Response: The HTTP response from the server.
        """
        return self.session.post('booking', json=payload.model_dump(mode='json'))
