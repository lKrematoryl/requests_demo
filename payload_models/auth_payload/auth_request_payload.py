from ..payload_base import AuthBaseRequest

"""
This file contains single class to follow general payload structure schema. In real life application authentication 
related schemas will be aither have significantly more payloads to be separated into several files, or response and
request payloads will be grouped into single dedicated file 
"""

class AuthRequestPayload(AuthBaseRequest):
    username: str
    password: str
