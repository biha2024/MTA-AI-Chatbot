from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Chat History
chat_history = []

# FAQ Database
faq = {
    "hello": "Hello! Welcome to MTA AI Chatbot.",
    "hi": "Hi! Welcome to MTA AI Chatbot.",
    "how are you": "I am fine. Thank you for asking.",
    "how are u": "I am fine. Thank you for asking.",
    "who are you": "I am MTA AI Chatbot. How can I help you?",
    "course": "We offer IT, Software Engineering and Computer Science courses.",
    "courses": "We offer IT, Software Engineering and Computer Science courses.",
    "admission": "Admissions are open from Monday to Friday.",
    "contact": "You can contact us at info@mta.com.",
    "fees": "Please contact the administration office for course fees.",
    "location": "Our institute is located in Sri Lanka.",
    "thank you": "You're welcome!",
    "thanks": "You're welcome!",
    "bye": "Goodbye! Have a nice day."
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_message = data["message"]

    message = user_message.lower().strip()

    if message in faq:
        reply = faq[message]
    else:
        reply = (
            "Sorry, I don't understand that question. "
            "Try words like: hello, course, admission, contact, "
            "fees, location, how are you."
        )

    chat_history.append({
        "user": user_message,
        "bot": reply
    })

    return jsonify({
        "reply": reply
    })

@app.route("/history")
def history():
    return jsonify(chat_history)

if __name__ == "__main__":
    app.run(debug=True)