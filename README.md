README

# Ementora FAQ Chatbot
This is a python Flask-based chatbot designed to answer frequently asked questions (FAQs) about the Ementora platform, currently running on localhost.

## Features
- Accepts basic user details (name, email, interest, role).
- Matches user input with predefined FAQs.
- Returns chatbot-like responses via a user-friendly web interface.

## How to Run

1. Install Flask: 
   pip install flask
   

2. Run the Flask server:
   python app.py
   

3. Open your browser and go to: 
   http://127.0.0.1:5000/
   

## File Structure
- `chatbot2.py` Flask backend logic.
- `html.html` Frontend chatbot interface.
- `README.md` (This file) Project overview.

## Example Format for User Details
When prompted, provide your details in the following format:
name: John Doe, email: john@example.com, interest: AI, role: student
