# 🏨 Hotel Chatbot

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![LangChain](https://img.shields.io/badge/LangChain-Latest-green.svg)](https://langchain.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--5--mini-orange.svg)](https://openai.com/)

A sophisticated hotel chatbot that intelligently routes guest requests to appropriate hotel departments using LangChain's routing capabilities and OpenAI's language models.

## 🎯 Overview

This project demonstrates an intelligent **Hotel Router Agent** that analyzes guest requests and automatically directs them to the most appropriate hotel department. It's designed as a practical example of AI-powered request delegation in hospitality applications, ensuring guests get connected to the right department quickly and efficiently.

## ✨ Features

### 🔄 Intelligent Routing
- **AI-Powered Classification**: Uses OpenAI's GPT-5-mini to analyze and categorize guest requests
- **Multi-Department Support**: Covers all major hotel operations with specialized handlers
- **Context-Aware Processing**: Understands guest intent and routes accordingly

### 🏨 Comprehensive Department Coverage

| Department | Capabilities |
|------------|-------------|
| 🏢 **Front Desk** | Check-in/out, policies, directions, lost & found |
| 📅 **Reservations** | Room availability, pricing, special requests, group bookings |
| 🧹 **Housekeeping** | Extra supplies, cleaning services, laundry |
| 🍽️ **Dining** | Restaurant menus, room service, table reservations |
| 🎩 **Concierge** | Local attractions, transportation, event tickets |
| 🔧 **Technical Support** | WiFi issues, TV/AC problems, maintenance |
| 💰 **Billing** | Payment methods, invoices, refunds |
| 💆 **Spa & Wellness** | Spa treatments, gym schedules, wellness packages |
| 👔 **Management** | Complaints, VIP services, escalations |

### 🎮 Interactive Experience
- **Command-line Interface**: Easy-to-use terminal interface
- **Demo Mode**: Predefined test cases showcasing routing capabilities
- **Interactive Chat**: Real-time conversation with the chatbot
- **Statistics Dashboard**: View department usage and performance metrics

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key
- Poetry (recommended) or pip

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/hamidreza23/hotel-chatbot-router-agent.git
   cd hotel-chatbot
   ```

2. **Install dependencies**:
   ```bash
   # Using Poetry (recommended)
   poetry install
   poetry shell
   
   # Or using pip
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   ```bash
   cp env.example .env
   # Edit .env and add your OpenAI API key
   echo "OPENAI_API_KEY=your_api_key_here" > .env
   ```

### Running the Application

```bash
python app.py
```

Choose from the menu:
1. **Demo Mode** - Run predefined test cases
2. **Interactive Mode** - Chat with the bot in real-time
3. **Exit** - Close the application

## 📱 Usage Examples

### Front Desk Inquiries
```
👤 Guest: "What time is check-in?"
🏨 Front Desk: Check-in time is 3:00 PM. Please have your ID and credit card ready.
```

### Housekeeping Requests
```
👤 Guest: "I need extra towels"
🧹 Housekeeping: I'll have extra towels delivered to your room. How many do you need?
```

### Technical Support
```
👤 Guest: "My WiFi is not working"
🔧 Technical Support: I can help with WiFi connectivity issues. What specific problem are you experiencing?
```

### Concierge Services
```
👤 Guest: "I need a taxi to the airport"
🎩 Concierge: I can arrange transportation including taxis, car services, or rideshare options.
```

## 🏗️ Architecture

```
Guest Request → Hotel Chatbot → AI Router → Department Handler → Response
```

### Components

- **`hotel_chatbot/core.py`**: Main chatbot orchestration and routing logic
- **`hotel_chatbot/handlers.py`**: Specialized department handlers
- **`app.py`**: Command-line interface and user interaction
- **Environment Configuration**: OpenAI API integration and settings

### Technology Stack

- **[LangChain](https://langchain.com/)**: Framework for building applications with LLMs
- **[OpenAI GPT-5-mini](https://openai.com/)**: Language model for request classification
- **Python 3.8+**: Core programming language
- **Poetry**: Dependency management

## 🔧 Customization

### Adding New Departments

1. **Create a new handler** in `hotel_chatbot/handlers.py`:
   ```python
   class CustomDepartmentHandler:
       def __init__(self):
           self.request_history = []
       
       def process_request(self, request: str) -> Dict[str, Any]:
           # Your custom logic here
           pass
   ```

2. **Update the core system** in `hotel_chatbot/core.py`:
   - Add the handler to the `handlers` dictionary
   - Update the router prompt to include the new department

3. **Test your changes**:
   ```bash
   python app.py
   ```

### Modifying Routing Logic

Edit the system prompt in `hotel_chatbot/core.py` to:
- Add new department categories
- Change classification criteria
- Improve routing accuracy
- Handle edge cases

## 📊 Performance Metrics

The chatbot tracks comprehensive statistics:
- **Request Distribution**: How requests are routed across departments
- **Department Usage**: Individual department performance
- **Response Quality**: Success rates and error handling
- **Historical Data**: Complete request history with timestamps

View statistics by typing `stats` in interactive mode.

## 🧪 Testing

The application includes built-in testing through demo mode:

```bash
python app.py
# Select option 1 for demo mode
```

This runs 10 test cases covering all departments and displays routing accuracy.

## 🔮 Future Enhancements

- **Real Hotel API Integration**: Connect with property management systems
- **Multi-language Support**: International hotel operations
- **Voice Integration**: Speech-to-text and text-to-speech
- **Web Interface**: Browser-based chat interface
- **Mobile App**: Native iOS/Android applications
- **Analytics Dashboard**: Advanced reporting and insights

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

### Development Setup

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **[LangChain](https://langchain.com/)** - For the excellent framework for building LLM applications
- **[OpenAI](https://openai.com/)** - For providing powerful language models
- **Hospitality Industry** - For inspiring real-world use cases and requirements

## 📞 Support

If you have any questions or need help getting started:

1. Check the [Issues](https://github.com/hamidreza23/hotel-chatbot-router-agent/issues) page
2. Create a new issue if you can't find an answer
3. Reach out to the maintainers

---

**Made with ❤️ for the hospitality industry**

*Transform your hotel's guest experience with intelligent request routing!*
