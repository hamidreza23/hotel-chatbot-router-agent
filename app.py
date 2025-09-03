#!/usr/bin/env python3
"""
Hotel Chatbot Application

A simple command-line interface for the hotel chatbot that demonstrates
intelligent routing of guest requests to appropriate hotel departments.
"""

import sys
import logging
from hotel_chatbot import HotelChatbot

# Set up logging
logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def run_demo():
    """Run a demonstration with predefined test cases."""
    print("🏨 HOTEL CHATBOT DEMONSTRATION")
    print("="*80)
    
    # Initialize the chatbot
    chatbot = HotelChatbot()
    
    if not chatbot.is_available():
        print("❌ Hotel chatbot is not available. Please check your configuration.")
        print("Make sure you have set your OPENAI_API_KEY in your environment variables.")
        return
    
    # Test cases demonstrating different departments
    test_cases = [
        {
            "description": "Check-in Inquiry",
            "request": "What time is check-in?",
            "expected_department": "front_desk"
        },
        {
            "description": "Room Booking Request",
            "request": "I need to book a room for next weekend",
            "expected_department": "reservations"
        },
        {
            "description": "Housekeeping Request",
            "request": "Can I get extra towels for my room?",
            "expected_department": "housekeeping"
        },
        {
            "description": "Restaurant Information",
            "request": "What's on the restaurant menu tonight?",
            "expected_department": "dining"
        },
        {
            "description": "Concierge Service",
            "request": "I need a taxi to the airport tomorrow morning",
            "expected_department": "concierge"
        },
        {
            "description": "Technical Issue",
            "request": "My WiFi is not working in the room",
            "expected_department": "technical_support"
        },
        {
            "description": "Billing Question",
            "request": "I have a question about my bill",
            "expected_department": "billing"
        },
        {
            "description": "Spa Booking",
            "request": "I want to book a massage appointment",
            "expected_department": "spa_wellness"
        },
        {
            "description": "Management Escalation",
            "request": "I need to speak to a manager about a complaint",
            "expected_department": "management"
        },
        {
            "description": "Unclear Request",
            "request": "I need help with something",
            "expected_department": "unclear"
        }
    ]
    
    print("\n🧪 Running Test Cases:")
    print("-" * 60)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n{i}. {test_case['description']}")
        print(f"   Request: {test_case['request']}")
        print(f"   Expected Department: {test_case['expected_department']}")
        
        try:
            result = chatbot.process_request(test_case['request'])
            actual_department = result.get('department', 'Unknown')
            message = result.get('message', 'N/A')
            
            print(f"   Actual Department: {actual_department}")
            print(f"   Response: {message[:80]}...")
            
            # Check if routing was correct
            if actual_department == test_case['expected_department']:
                print("   ✅ Routing: CORRECT")
            else:
                print("   ❌ Routing: INCORRECT")
                
        except Exception as e:
            print(f"   ❌ Error: {str(e)}")
    
    # Display statistics
    chatbot.display_stats()


def run_interactive():
    """Run the chatbot in interactive mode."""
    print("\n🏨 Hotel Chatbot Interactive Mode")
    print("="*80)
    print("Type 'quit' to exit, 'stats' for statistics, 'help' for guidance")
    print("-" * 80)
    
    # Initialize the chatbot
    chatbot = HotelChatbot()
    
    if not chatbot.is_available():
        print("❌ Hotel chatbot is not available. Please check your configuration.")
        print("Make sure you have set your OPENAI_API_KEY in your environment variables.")
        return
    
    while True:
        try:
            user_input = input("\n👤 Guest Request: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("👋 Thank you for using our hotel chatbot. Have a wonderful stay!")
                break
            
            if user_input.lower() == 'stats':
                chatbot.display_stats()
                continue
            
            if user_input.lower() == 'help':
                print_help()
                continue
            
            if not user_input:
                print("❌ Please enter a valid request.")
                continue
            
            print(f"\n📝 Processing: {user_input}")
            print("-" * 60)
            
            result = chatbot.process_request(user_input)
            
            if result.get('status') == 'error':
                print(f"❌ Error: {result.get('message', 'Unknown error')}")
            else:
                department = result.get('department', 'Unknown')
                message = result.get('message', 'No response available')
                assistance = result.get('assistance', '')
                
                print(f"🏨 Department: {department.title().replace('_', ' ')}")
                print(f"📤 Response: {message}")
                if assistance:
                    print(f"👥 Assistance: {assistance}")
            
        except KeyboardInterrupt:
            print("\n\n👋 Thank you for using our hotel chatbot!")
            break
        except Exception as e:
            logger.error(f"Error in interactive mode: {e}")
            print(f"❌ Error: {str(e)}")


def print_help():
    """Print help information for using the chatbot."""
    print("\n📖 HOTEL CHATBOT HELP")
    print("="*50)
    print("You can ask about any hotel service. Here are some examples:")
    print()
    print("🏢 Front Desk:")
    print("   • 'What time is check-in?'")
    print("   • 'I lost my room key'")
    print()
    print("📅 Reservations:")
    print("   • 'I want to book a room'")
    print("   • 'What are your rates?'")
    print()
    print("🧹 Housekeeping:")
    print("   • 'I need extra towels'")
    print("   • 'Can someone clean my room?'")
    print()
    print("🍽️ Dining:")
    print("   • 'What's on the menu?'")
    print("   • 'I want to order room service'")
    print()
    print("🎩 Concierge:")
    print("   • 'I need a taxi'")
    print("   • 'What attractions are nearby?'")
    print()
    print("🔧 Technical Support:")
    print("   • 'My WiFi isn't working'")
    print("   • 'The TV is broken'")
    print()
    print("💰 Billing:")
    print("   • 'I need my bill'")
    print("   • 'Can I pay with cash?'")
    print()
    print("💆 Spa & Wellness:")
    print("   • 'I want to book a massage'")
    print("   • 'What are the gym hours?'")
    print()
    print("👔 Management:")
    print("   • 'I need to speak to a manager'")
    print("   • 'I have a complaint'")
    print()
    print("Special commands:")
    print("   • 'stats' - View department statistics")
    print("   • 'help' - Show this help message")
    print("   • 'quit' - Exit the chatbot")


def main():
    """Main application entry point."""
    print("🏨 Welcome to the Hotel Chatbot!")
    print("Choose an option:")
    print("1. Run demonstration with test cases")
    print("2. Interactive chat mode")
    print("3. Exit")
    
    while True:
        try:
            choice = input("\nEnter your choice (1-3): ").strip()
            
            if choice == '1':
                run_demo()
                break
            elif choice == '2':
                run_interactive()
                break
            elif choice == '3':
                print("👋 Goodbye!")
                break
            else:
                print("❌ Please enter 1, 2, or 3")
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            sys.exit(0)
        except Exception as e:
            logger.error(f"Error in main menu: {e}")
            print(f"❌ Error: {str(e)}")


if __name__ == "__main__":
    main()
