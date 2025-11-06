from flask import Flask, render_template, request, session, jsonify, redirect, url_for
import os
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get('SESSION_SECRET', 'dev-secret-key-change-in-production')

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/chatbot', methods=['GET', 'POST'])
def chatbot():
    if request.method == 'POST':
        task_type = request.form.get('task_type')
        task_title = request.form.get('task_title')
        assignees = request.form.get('assignees')
        deadline = request.form.get('deadline')
        
        session['task_info'] = {
            'task_type': task_type,
            'task_title': task_title,
            'assignees': assignees,
            'deadline': deadline
        }
        
        session['messages'] = []
        session.modified = True
    
    if 'task_info' not in session:
        return redirect(url_for('home'))
    
    messages = session.get('messages', [])
    return render_template('chatbot.html', task_info=session['task_info'], messages=messages)

@app.route('/api/get_messages', methods=['GET'])
def get_messages():
    messages = session.get('messages', [])
    return jsonify({'messages': messages})

@app.route('/api/send_message', methods=['POST'])
def send_message():
    data = request.get_json()
    user_message = data.get('message', '').strip()
    
    if 'messages' not in session:
        session['messages'] = []
    
    session['messages'].append({
        'type': 'user',
        'text': user_message,
        'timestamp': datetime.now().isoformat()
    })
    
    message_count = len([m for m in session['messages'] if m['type'] == 'user'])
    
    if len(user_message) < 10:
        ai_response = "هل يمكنك توضيح مزيد من التفاصيل؟"
        is_complete = False
    elif message_count < 3:
        ai_response = "ممتاز! هل يمكنك إضافة تفاصيل أكثر حول المتطلبات والأهداف المحددة؟"
        is_complete = False
    else:
        ai_response = "شكرًا! تم جمع المعلومات المطلوبة، جاري إنشاء المهمة النهائية..."
        is_complete = True
    
    session['messages'].append({
        'type': 'ai',
        'text': ai_response,
        'timestamp': datetime.now().isoformat()
    })
    
    session.modified = True
    
    return jsonify({
        'response': ai_response,
        'is_complete': is_complete
    })

@app.route('/final-task', methods=['GET', 'POST'])
def final_task():
    if request.method == 'POST':
        data = request.get_json()
        session['task_description'] = data.get('description', '')
        session.modified = True
    
    task_info = session.get('task_info', {})
    messages = session.get('messages', [])
    task_description = session.get('task_description', '')
    
    user_messages = [m['text'] for m in messages if m['type'] == 'user']
    combined_description = task_description if task_description else ' '.join(user_messages)
    
    final_json = {
        "نوع_المهمة": task_info.get('task_type', ''),
        "عنوان_المهمة": task_info.get('task_title', ''),
        "المكلفون": task_info.get('assignees', ''),
        "الموعد_النهائي": task_info.get('deadline', ''),
        "وصف_المهمة": combined_description,
        "الحالة": "جديدة",
        "الأولوية": "متوسطة",
        "تاريخ_الإنشاء": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    
    session['final_json'] = final_json
    session.modified = True
    
    return render_template('final_task.html', task_json=final_json, task_info=task_info)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
