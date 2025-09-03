"""
Core hotel chatbot functionality including routing and coordination.

This module contains the main HotelChatbot class that orchestrates
the routing of guest requests to appropriate department handlers.
"""

import json
import logging
from typing import Dict, Any, Optional
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableBranch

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

# Set up logging
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()


class HotelChatbot:
    """
    Main hotel chatbot class that routes guest requests to appropriate departments.
    
    This class initializes all department handlers and the LangChain routing system
    to intelligently categorize and route guest requests.
    """
    
    def __init__(self, model_name: str = "gpt-5-mini"):
        """
        Initialize the hotel chatbot with all department handlers and routing system.
        
        Args:
            model_name: The OpenAI model to use for request classification
        """
        self.model_name = model_name
        self.llm = None
        self.router_chain = None
        self.coordinator_agent = None
        
        # Initialize all department handlers
        self.handlers = {
            'front_desk': FrontDeskHandler(),
            'reservations': ReservationsHandler(),
            'housekeeping': HousekeepingHandler(),
            'dining': DiningHandler(),
            'concierge': ConciergeHandler(),
            'technical_support': TechnicalSupportHandler(),
            'billing': BillingHandler(),
            'spa_wellness': SpaWellnessHandler(),
            'management': ManagementHandler(),
            'unclear': UnclearHandler()
        }
        
        # Initialize the routing system
        self._initialize_llm()
        self._initialize_router()
        self._initialize_coordinator()
    
    def _initialize_llm(self):
        """Initialize the language model for request classification."""
        try:
            self.llm = ChatOpenAI(model=self.model_name)
            logger.info(f"Hotel Chatbot LLM initialized successfully with model: {self.model_name}")
        except Exception as e:
            logger.error(f"Failed to initialize LLM: {e}")
            self.llm = None
    
    def _initialize_router(self):
        """Initialize the routing chain for request classification."""
        if not self.llm:
            logger.error("Cannot initialize router - LLM not available")
            return
        
        hotel_router_prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an intelligent hotel routing agent that analyzes guest requests and directs them to the appropriate hotel department.

            Analyze the guest's request and determine which hotel department should handle it:
            
            - **Front Desk / Reception**: General inquiries, check-in/out, policies, directions, lost & found
            - **Reservations & Booking**: Room availability, pricing, special requests, group bookings
            - **Housekeeping**: Extra supplies, cleaning requests, laundry service
            - **Room Service / Dining**: Restaurant info, food ordering, table reservations
            - **Concierge**: Local attractions, transportation, event tickets, activities
            - **Technical Support / Maintenance**: WiFi issues, TV/AC problems, broken items
            - **Billing & Accounts**: Payment methods, invoices, refunds
            - **Spa & Wellness / Gym**: Spa treatments, gym schedules, wellness packages
            - **Management / Escalations**: Complaints, feedback, VIP handling, manager requests
            
            Examples:
            - "What time is check-in?" → 'front_desk'
            - "I need to book a room" → 'reservations'
            - "Can I get extra towels?" → 'housekeeping'
            - "What's on the restaurant menu?" → 'dining'
            - "I need a taxi to the airport" → 'concierge'
            - "My WiFi is not working" → 'technical_support'
            - "I have a billing question" → 'billing'
            - "I want to book a massage" → 'spa_wellness'
            - "I need to speak to a manager" → 'management'
            
            ONLY output one word: 'front_desk', 'reservations', 'housekeeping', 'dining', 'concierge', 'technical_support', 'billing', 'spa_wellness', 'management', or 'unclear' if the request doesn't clearly fit any category."""),
            ("user", "{request}")
        ])
        
        try:
            self.router_chain = hotel_router_prompt | self.llm | StrOutputParser()
            logger.info("Hotel router chain initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize router chain: {e}")
            self.router_chain = None
    
    def _initialize_coordinator(self):
        """Initialize the coordinator agent that orchestrates the routing."""
        if not self.router_chain:
            logger.error("Cannot initialize coordinator - router chain not available")
            return
        
        # Create wrapper functions for each handler
        def process_request(handler_name: str):
            def wrapper(x):
                try:
                    handler = self.handlers[handler_name]
                    result = handler.process_request(x['request']['request'])
                    return json.dumps(result, indent=2)
                except Exception as e:
                    logger.error(f"Error in {handler_name} handler: {e}")
                    return json.dumps({
                        "status": "error",
                        "message": f"Failed to process {handler_name} request: {str(e)}"
                    }, indent=2)
            return wrapper
        
        # Define hotel routing branches
        hotel_branches = {
            department: RunnablePassthrough.assign(output=process_request(department))
            for department in self.handlers.keys()
        }
        
        # Create the delegation branch with all departments
        conditions = []
        for dept in self.handlers.keys():
            if dept != 'unclear':
                condition = lambda x, department=dept: x['decision'].strip().lower() == department
                conditions.append((condition, hotel_branches[dept]))
        
        hotel_delegation_branch = RunnableBranch(
            *conditions,
            hotel_branches["unclear"]  # Default fallback
        )
        
        # Main hotel coordinator agent
        self.coordinator_agent = {
            "decision": self.router_chain,
            "request": RunnablePassthrough()
        } | hotel_delegation_branch | (lambda x: x['output'])
        
        logger.info("Hotel coordinator agent initialized successfully")
    
    def process_request(self, request: str) -> Dict[str, Any]:
        """
        Process a guest request and return the response from the appropriate department.
        
        Args:
            request: The guest's request as a string
            
        Returns:
            Dict containing the department's response and routing information
        """
        if not self.coordinator_agent:
            return {
                "status": "error",
                "message": "Hotel chatbot is not properly initialized"
            }
        
        try:
            result = self.coordinator_agent.invoke({"request": request})
            return json.loads(result)
        except Exception as e:
            logger.error(f"Error processing request: {e}")
            return {
                "status": "error",
                "message": f"Failed to process request: {str(e)}"
            }
    
    def get_department_stats(self) -> Dict[str, Any]:
        """
        Get statistics from all department handlers.
        
        Returns:
            Dict containing statistics for each department
        """
        stats = {}
        
        for dept_name, handler in self.handlers.items():
            if hasattr(handler, 'get_request_history'):
                history = handler.get_request_history()
            elif hasattr(handler, 'get_booking_history'):
                history = handler.get_booking_history()
            elif hasattr(handler, 'get_unclear_requests'):
                history = handler.get_unclear_requests()
            else:
                history = []
            
            stats[dept_name] = {
                "total_requests": len(history),
                "recent_requests": history[-3:] if history else []
            }
        
        return stats
    
    def display_stats(self):
        """Display formatted statistics for all departments."""
        print("\n" + "="*80)
        print("🏨 HOTEL DEPARTMENT STATISTICS")
        print("="*80)
        
        stats = self.get_department_stats()
        
        department_info = {
            'front_desk': ("🏢", "Front Desk"),
            'reservations': ("📅", "Reservations"),
            'housekeeping': ("🧹", "Housekeeping"),
            'dining': ("🍽️", "Dining"),
            'concierge': ("🎩", "Concierge"),
            'technical_support': ("🔧", "Technical Support"),
            'billing': ("💰", "Billing"),
            'spa_wellness': ("💆", "Spa & Wellness"),
            'management': ("👔", "Management"),
            'unclear': ("❓", "Unclear Requests")
        }
        
        for dept_name, (emoji, display_name) in department_info.items():
            dept_stats = stats.get(dept_name, {"total_requests": 0, "recent_requests": []})
            print(f"\n{emoji} {display_name}:")
            print(f"   Total requests: {dept_stats['total_requests']}")
            
            if dept_stats['recent_requests']:
                print("   Recent requests:")
                for req in dept_stats['recent_requests']:
                    req_text = req.get('request', 'N/A')[:50]
                    print(f"     - {req.get('id', 'N/A')}: {req_text}...")
        
        print("="*80)
    
    def is_available(self) -> bool:
        """Check if the chatbot is properly initialized and available."""
        return all([
            self.llm is not None,
            self.router_chain is not None,
            self.coordinator_agent is not None
        ])
    
    def get_health_status(self) -> Dict[str, Any]:
        """Get the health status of the chatbot system."""
        return {
            "status": "healthy" if self.is_available() else "unhealthy",
            "llm_initialized": self.llm is not None,
            "router_initialized": self.router_chain is not None,
            "coordinator_initialized": self.coordinator_agent is not None,
            "departments_loaded": len(self.handlers),
            "model_name": self.model_name
        }
