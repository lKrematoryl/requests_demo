import pytest_check as check

from .preconditions import AdminLogin


class TestBooking(AdminLogin):

    def test_get_all_bookings_id(self):
        response = self.api.booking_client.get_bookings_id()

        check.is_true(response.ok, msg=f'Unable to retrieve existing bookings IDs.')

    def test_create_booking(self):
        payload = self.payload.booking.valid()
        response = self.api.booking_client.create_booking(payload)
        check.is_true(response.ok, msg=f'Unable to create new booking. '
                                       f'Error: {response.status_code}; \n'
                                       f'Response: {response.text}.')
