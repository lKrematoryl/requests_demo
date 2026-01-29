from abc import ABC, abstractmethod

"""
This is an abstract factory that defines the structure of any payload creational factory.
As current framework contains only Booking payload factory it's not visually and practically to have this abstract 
factory. Nevertheless it's purpose is to ensure strict structure in case of adding new payload payload_factories.
Added as an architectural step and for demo purposes 
"""

class PayloadFactoryBase(ABC):

    @classmethod
    @abstractmethod
    def valid(cls):
        pass

    @classmethod
    @abstractmethod
    def corrupt(cls):
        pass

    @classmethod
    @abstractmethod
    def none_values(cls):
        pass

    @classmethod
    @abstractmethod
    def empty_values(cls):
        pass
