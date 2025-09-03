#!/bin/bash
# Hotel Chatbot Quick Start Script

echo "🏨 Hotel Chatbot - Quick Start"
echo "=============================="

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check if .env file exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found. Creating from example..."
    cp env.example .env
    echo "📝 Please edit .env file and add your OPENAI_API_KEY"
    echo "   Example: OPENAI_API_KEY=your_api_key_here"
    echo ""
    read -p "Press Enter after setting up your API key to continue..."
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Run the application
echo "🚀 Starting Hotel Chatbot..."
echo ""
python app.py
