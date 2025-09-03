"""
Hotel Chatbot - A LangChain-based routing agent for hotel guest services.

This package provides intelligent routing of guest requests to appropriate hotel departments
using LangChain and OpenAI's language models.
"""

__version__ = "1.0.0"
__author__ = "Hotel Chatbot Team"

from .core import HotelChatbot
from .handlers import (
    FrontDeskHandler,
    ReservationsHandler,
    HousekeepingHandler,
    DiningHandler,
    ConciergeHandler,
    TechnicalSupportHandler,
    BillingHandler,
    SpaWellnessHandler,
    ManagementHandler,
    UnclearHandler
)

__all__ = [
    "HotelChatbot",
    "FrontDeskHandler",
    "ReservationsHandler", 
    "HousekeepingHandler",
    "DiningHandler",
    "ConciergeHandler",
    "TechnicalSupportHandler",
    "BillingHandler",
    "SpaWellnessHandler",
    "ManagementHandler",
    "UnclearHandler"
]
