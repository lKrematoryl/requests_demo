# Python API Test Automation Framework (Demo)

A robust, scalable, and type-safe **Proof-of-Concept** test automation framework built with **Python**, **Pytest**, and **Pydantic V2**.

This project demonstrates professional engineering practices—including strict schema validation, immutable data handling, and a "Single Source of Truth" architecture—applied to a real-world scenario.

**Target Application:** [Restful Booker API](https://restful-booker.herokuapp.com/apidoc/index.html)

> ⚠️ **Disclaimer:** This framework targets a public sandbox environment. Not all tests or requests may function consistently due to shared environment limitations, data resets, or server instability.
## 🏗 Architecture & Design Philosophy

This framework is built on four core pillars:

1. **Focus on request library**: This framework heavily focused only on one particular library -- **requests**. Other instruments are used only to extent of necessity, e.g. pytest
2. **Strict Type Safety**: All requests and responses are modeled using **Pydantic V2**. We do not pass raw dictionaries; we pass typed objects.
3. **Smart Clients**: The API clients act as intelligent gateways. They handle "Just-In-Time" data transformation (flattening nested objects, filtering optional parameters) immediately before the request is sent, ensuring the test code remains clean and high-level.
4. **Registry Pattern**: We avoid "import soup" by using centralized registries (`SchemaRegistry`, `PayloadRegistry`). Test classes access everything via `self.schema` and `self.payload`.
5. **Factory Pattern**: Data generation is handled by robust factories that support:
    * **Valid Data**: Randomly generated valid payloads.
    * **Custom Data**: Valid payloads with specific overrides.
    * **Corrupted Data**: Invalid types for negative testing.
    * **Empty/None Data**: Boundary testing for optional fields.
6. **Naming**: all api requests' names are taken from documentation wothout changes

## 🛠 Tech Stack

* **Language**: Python 3.13+
* **Test Runner**: [Pytest](https://docs.pytest.org/)
* **Validation**: [Pydantic V2](https://docs.pydantic.dev/) (Strict Models)
* **HTTP Client**: [requests](https://requests.readthedocs.io/)
* **Data Generation**: [faker](https://faker.readthedocs.io/)
* **Utilities**: `icecream` (Debugging), `pytest-check` (Soft Assertions)

## 🧩 Adding New Endpoints

1.  **Define Models**: Create Request/Response Pydantic models in `payload_models/` (e.g., `payload_models/booking_payload/`).
2.  **Register Schemas**: Add the new models to `src/registry.py` (if you are maintaining a Schema Registry there) or ensure they are exported for use.
3.  **Create Factory**: Add a factory class in `src/payload_factories/` and register it in `src/registry.py` (inside the `PayloadRegistry` class).
4.  **Update Client**: Add the method to the relevant Client class in `src/clients/` (e.g., `booking_client.py`).
5.  **Write Test**: Create a new test in `tests/` using `self.payload` and `self.api` to access your new factories and client methods.

## 📂 Project Structure

```text
## 📂 Project Structure

```text
├── payload_models               # Pydantic Models (Strict Type Definitions)
│   ├── auth_payload             # Auth-related models
│   ├── booking_payload          # Booking-related models
│   └── payload_base.py          # Base model classes
├── src
│   ├── clients                  # Smart API Clients (HTTP Layer)
│   │   ├── auth_client.py
│   │   ├── base_client.py       # Requests Session Wrapper
│   │   └── booking_client.py
│   ├── payload_factories        # Data Generation (Faker/Custom)
│   │   ├── auth_factory.py
│   │   ├── base_factory.py
│   │   └── booking_payload_factory.py
│   └── registry.py              # Single Source of Truth (Payload/Schema Registry)
├── tests                        # Test Suites
│   ├── preconditions.py         # Setup helpers
│   ├── test_auth.py
│   └── test_booking.py
├── utils                        # Configuration & Helpers
│   ├── config.py
│   └── helpers.py
├── .env                         # Environment Secrets
├── conftest.py                  # Pytest Fixtures (Dependency Injection)
├── pytest.ini                   # Test Runner Configuration
├── requirements.txt             # Project Dependencies
└── README.md
