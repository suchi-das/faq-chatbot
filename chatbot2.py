from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

faq_data = {
    "what is ementora": "Ementora is a career mentoring platform designed to connect students and professionals with experienced mentors.",
    "how to join a session": "To join a session, sign up on the website, log in, and choose your preferred mentor and available time slot.",
    "is it free": "eMentora offers both free and premium sessions, depending on the mentor and program.",
    "how can i become a mentor": "To become a mentor, fill out the mentor registration form on our website and complete the verification process.",
    "what programs are offered": "We offer mentorship in career guidance, interview prep, resume review, and skill development workshops.",
    "who can become a mentor on ementora": "Experienced professionals from various industries can apply to become mentors after completing our verification process.",
    "how do i book a mentoring session": "You can book a mentoring session by selecting a mentor’s available time slots on the Ementora platform after signing up.",
    "can i change my mentor later": "Yes, you can switch mentors anytime by updating your preferences in your account settings.",
    "are mentoring sessions online or in-person": "Most sessions are conducted online via video or audio calls to provide flexibility for both mentors and mentees.",
    "is my personal information safe with ementora": "We prioritize your privacy and use industry-standard security measures to protect your data.",
    "does ementora provide certificates after sessions": "Currently, eMentora does not provide certificates but focuses on practical career mentoring and skill development.",
    "how much do mentoring sessions cost": "Some sessions are free while others are paid, depending on the mentor and program you choose.",
    "how can i contact ementora support": "You can contact support anytime by emailing support@ementora.com or using the contact form on our website.",
    "does ementora have a mobile app": "Yes, Ementora has a mobile app available for both iOS and Android devices for easy access on the go."
}

user_data = {
    "name": None,
    "email": None,
    "interest": None,
    "role": None
}

@app.route('/')
def index():
    return send_from_directory('.', 'html.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    message = data.get("message", "").strip().lower()

    responses = []

    # Handle greeting and ask for user info
    if message == "hi":
        responses.append("Hey User! Welcome to Ementora chatbot! Before we begin, may I know your name, email, interest, and your role (e.g., student or professional)? Please provide them in this format:\n\nname: [Your Name], email: [Your Email], interest: [Your Interest], role: [Your Role]")
        return jsonify({"response": " ".join(responses)})

    # Check if user gave profile info in one sentence
    if all(keyword in message for keyword in ["name:", "email:", "interest:", "role:"]):
        try:
            parts = [part.strip() for part in message.split(",")]
            for part in parts:
                if part.startswith("name:"):
                    user_data["name"] = part.split(":", 1)[1].strip()
                elif part.startswith("email:"):
                    user_data["email"] = part.split(":", 1)[1].strip()
                elif part.startswith("interest:"):
                    user_data["interest"] = part.split(":", 1)[1].strip()
                elif part.startswith("role:"):
                    user_data["role"] = part.split(":", 1)[1].strip()

            responses.append(f"Thanks {user_data['name']}! Your email is {user_data['email']}, you're interested in {user_data['interest']} and your role is {user_data['role']}.")
        except Exception as e:
            responses.append("Oops! Couldn't process your details. Please use the format: name: [Your Name], email: [Your Email], interest: [Your Interest], role: [Your Role]")
        return jsonify({"response": " ".join(responses)})

    # If user info is not complete, prompt them
    if None in user_data.values():
        responses.append("Please share your name, email, interest, and role first in this format:\nname: [Your Name], email: [Your Email], interest: [Your Interest], role: [Your Role]")
        return jsonify({"response": " ".join(responses)})

    # FAQ matching
    matched = False
    for question, answer in faq_data.items():
        if question in message:
            responses.append(answer)
            matched = True
            break

    if not matched:
        responses.append("I'm sorry, I didn't understand that. You can ask about our programs, joining sessions, or how to become a mentor.")

    return jsonify({"response": " ".join(responses)})

if __name__ == '__main__':
    app.run(debug=True)