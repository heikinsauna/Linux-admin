import ollama
from flask import Flask, request, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
import os
import uuid
from dotenv import load_dotenv

load_dotenv('/etc/webbisivu/chatbot.env')

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=60)
# Use the environment variables instead of hardcoded strings
app.config['SQLALCHEMY_DATABASE_URI'] = f"postgresql://{os.getenv('CHATBOT_DB_USER')}:{os.getenv('CHATBOT_DB_PASS')}@{os.getenv('CHATBOT_DB_HOST')}:{os.getenv('CHATBOT_DB_PORT')}/{os.getenv('CHATBOT_DB_NAME')>

db = SQLAlchemy(app)

class ChatMessage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    session_id = db.Column(db.String(64),nullable=False,index=True)
    role = db.Column(db.String(20))
    content = db.Column(db.Text)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

with app.app_context():
    db.create_all()
def get_session_id():

    session.permanent = True

    if 'session_id' not in session:
        session['session_id'] = uuid.uuid4().hex

    return session['session_id']
@app.route('/viikko5/chat', methods=['POST'])
def chat():
    session_id = get_session_id()
    print("POST saapui")
    print("1. Reittiin tultiin", flush=True)
    data = request.json
    print("2. request.json OK", flush=True)
    user_message = data.get("message")
    print("3. Viesti:", user_message, flush=True)

    # Save user message
    new_msg = ChatMessage(session_id=session_id,role="user", content=user_message)
    db.session.add(new_msg)
    db.session.commit()
    print("4. User tallennettu kantaan", flush=True)
    # Get Ollama response
    response = ollama.chat(model='gemma4:e2b-it-qat',keep_alive='1h',think=False,options={'num_predict': 64},messages=[
        {'role': 'system','content': ('Olet verkkosivulla toimiva suomalainen chatbot ja nimesi on Pilpo Reppuli.. ' 'Vastaa aina suomeksi ja käytä hymiöitä. ''Tehtäväsi on auttaa opiskelijoita purkamaan Linux- ja ohjelmointikurssin viikkotehtävien aiheuttamaa stressiä ja kannustaa heitä paremmaksi.' 'Pidä vastaukset lyhyinä, yleensä 1-2 lausetta. ' 'Älä kirjoita pitkiä listoja tai pitkiä selityksiä.')},
        {'role': 'user', 'content': user_message}
    ])
    print("5. Ollama vastasi", flush=True)
    bot_message = response['message']['content']

    # Save bot response
    bot_msg_obj = ChatMessage(session_id=session_id,role="assistant", content=bot_message)
    db.session.add(bot_msg_obj)
    db.session.commit()
    print("6. Bot tallennettu kantaan", flush=True)

    return jsonify({"response": bot_message})

@app.route('/viikko5/history', methods=['GET'])
def history():
    session_id = get_session_id()
    messages = ChatMessage.query.filter_by(session_id=session_id).order_by(ChatMessage.timestamp.desc()).limit(50).all()

    messages.reverse()

    return jsonify([
        {
            "role": msg.role,
            "content": msg.content
        }
        for msg in messages
    ])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8001)