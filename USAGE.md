# 🏨 Hotel Chatbot - Usage Guide

This guide will walk you through how to use the Hotel Chatbot project step by step.

## 🎯 Quick Start

### 1. Basic Usage
```bash
# Run the main hotel chatbot demonstration
python main.py

# This will:
# - Run through 10 hotel test cases
# - Show department statistics
# - Offer interactive mode
```

### 2. Interactive Mode
When prompted, type `y` to enter interactive mode:
```bash
🎮 Would you like to try the hotel chatbot interactively? (y/n): y
```

In interactive mode, you can:
- Type any guest request and see how it gets routed
- Type `stats` to see current department statistics
- Type `quit` to exit

## 🧪 Testing & Demo

### Run Comprehensive Hotel Demo
```bash
python hotel_demo.py
```
This showcases:
- Front desk and reception scenarios
- Reservations and booking requests
- Housekeeping and maintenance needs
- Dining and room service requests
- Concierge and local services
- Technical support and maintenance
- Billing and account inquiries
- Spa and wellness services
- Management escalations
- Edge cases and complex scenarios
- Performance metrics and analytics

### Run Test Suite
```bash
python test_routing.py
```
This tests:
- Routing accuracy across departments
- Handler functionality
- Overall system performance

## 📝 Example Guest Requests to Try

### Front Desk / Reception (should route to 'front_desk')
```
"What time is check-in?"
"I need to check out early tomorrow"
"I lost my room key"
"What is your cancellation policy?"
"Where is the swimming pool located?"
"Can you help me find my lost luggage?"
```

### Reservations & Booking (should route to 'reservations')
```
"I want to book a room for next weekend"
"What are your room rates for this month?"
"I need an extra bed in my room"
"Can I have a late check-out on Sunday?"
"I want to book 5 rooms for a wedding party"
"Do you have any special packages available?"
```

### Housekeeping (should route to 'housekeeping')
```
"I need extra towels for my room"
"Can someone clean my room now?"
"I need more pillows for my bed"
"Do you offer laundry service?"
"My room needs fresh sheets"
"Can I get an extra blanket?"
```

### Dining / Room Service (should route to 'dining')
```
"What's on the restaurant menu tonight?"
"I want to order room service"
"Can I make a reservation for dinner?"
"What are your breakfast hours?"
"Do you have vegetarian options?"
"I want to order pizza to my room"
```

### Concierge Services (should route to 'concierge')
```
"I need a taxi to the airport tomorrow"
"What are the best tourist attractions nearby?"
"Can you book tickets for the theater?"
"I want to go on a city tour"
"Where can I find good shopping?"
"Can you arrange a car rental for me?"
```

### Technical Support (should route to 'technical_support')
```
"My WiFi is not working in the room"
"The TV remote control is broken"
"My air conditioning is too cold"
"The shower is leaking"
"I can't connect to the internet"
"The lights in my room are flickering"
```

### Billing & Accounts (should route to 'billing')
```
"I need a copy of my bill"
"Can I pay with a different credit card?"
"I think there's an error on my invoice"
"Do you accept cash payments?"
"I need a receipt for my stay"
"Can I get a refund for unused services?"
```

### Spa & Wellness (should route to 'spa_wellness')
```
"I want to book a massage appointment"
"What are your gym hours?"
"Do you have a sauna?"
"I want to book a spa package"
"What fitness classes do you offer?"
"Can I use the swimming pool?"
```

### Management / Escalations (should route to 'management')
```
"I need to speak to a manager"
"I have a serious complaint about my room"
"I'm a VIP guest and need special attention"
"I want to give feedback about my stay"
"This is an urgent matter"
"I need to escalate this issue"
```

### Unclear Requests (should route to 'unclear')
```
"I need help with something"
"Can you do something for me?"
"I'm not sure what I want"
"Help me with my trip"
```

## 🔧 Customization

### Adding New Hotel Departments

1. **Create Department Handler Class**:
   ```python
   class CustomDepartmentHandler:
       def __init__(self):
           self.request_history = []
       
       def process_request(self, request: str) -> Dict[str, Any]:
           # Your custom logic here
           pass
   ```

2. **Update Hotel Router Prompt** to include your new department
3. **Add to Hotel Branches** dictionary
4. **Create a wrapper function** for the handler

### Modifying Routing Logic

The routing logic is controlled by the system prompt in `hotel_router_prompt`. You can modify this to:

- Add new departments
- Change classification criteria
- Improve routing accuracy
- Handle edge cases

## 📊 Understanding the Output

### Front Desk Response
```json
{
  "status": "success",
  "department": "front_desk",
  "category": "check_in",
  "request_id": "FD-20250903211507",
  "message": "Front Desk: Check-in time is 3:00 PM. Please have your ID and credit card ready.",
  "details": "Request: what the time of check in",
  "assistance": "A front desk agent will be with you shortly."
}
```

### Housekeeping Response
```json
{
  "status": "success",
  "department": "housekeeping",
  "category": "supplies",
  "request_id": "HK-20250903211242",
  "message": "Housekeeping: I'll have extra towels/pillows/blankets delivered to your room. How many do you need?",
  "details": "Request: i need a towel",
  "assistance": "A housekeeping staff member will attend to your request shortly."
}
```

### Billing Response
```json
{
  "status": "success",
  "department": "billing",
  "category": "invoice_requests",
  "message": "Billing: I can provide invoices, receipts, or billing statements. What do you need?",
  "details": "Request: i need my bill",
  "assistance": "A billing specialist will assist you shortly."
}
```

### Unclear Request Response
```json
{
  "status": "unclear",
  "department": "unclear",
  "category": "unclear_request",
  "request_id": "UNC-20250903202839",
  "message": "I'm not sure which department can best help you. Here are some suggestions:",
  "details": "Original request: I need help with something",
  "suggestions": ["For room issues: 'My TV is not working'", ...],
  "help": "Please rephrase your request or choose from the suggestions above."
}
```

## 🐛 Troubleshooting

### Common Issues

1. **LLM Initialization Failed**
   - Check your OpenAI API key in `.env`
   - Ensure you have sufficient API credits

2. **Import Errors**
   - Install dependencies: `pip install -r requirements.txt`
   - Or use Poetry: `poetry install`

3. **Routing Accuracy Issues**
   - The router uses AI classification, so results may vary
   - Check the router prompt for classification criteria

### Debug Mode

Enable detailed logging by modifying the logging level in `main.py`:
```python
logging.basicConfig(level=logging.DEBUG, ...)
```

## 📈 Performance Monitoring

### View Department Statistics
- Run any script and see department statistics at the end
- In interactive mode, type `stats` to see current stats

### Key Metrics
- **Total Requests**: Overall system usage
- **Request Distribution**: How requests are split across departments
- **Success Rate**: Percentage of requests successfully routed
- **Department Performance**: Individual department statistics

## 🔮 Advanced Usage

### Batch Processing
You can modify the code to process multiple guest requests at once:
```python
requests = ["request1", "request2", "request3"]
for request in requests:
    result = hotel_coordinator_agent.invoke({"request": request})
    # Process result
```

### Custom Response Formatting
Modify the department response format by changing the return structure in each handler class.

### Integration with Hotel Systems
The handlers can be modified to integrate with real hotel management systems, PMS, and external services.

## 🎓 Learning Path

1. **Start with `main.py`** - Understand the basic hotel chatbot flow
2. **Try interactive mode** - Experiment with different guest requests
3. **Run the hotel demo** - See various hotel scenarios in action
4. **Examine the test suite** - Understand expected behavior
5. **Modify departments** - Add your own hotel functionality
6. **Customize routing** - Adjust classification logic for your hotel

## 🚀 Next Steps

After mastering the basics:
- Add real hotel API integrations
- Implement PMS connectivity
- Create a web interface for guests
- Add more specialized hotel departments
- Implement advanced routing logic
- Add machine learning for routing optimization
- Integrate with hotel mobile apps
- Add multi-language support for international hotels

---

**Happy Hotel Chatboting! 🏨**

For more examples and advanced usage, check the main code and experiment with different guest request types.
