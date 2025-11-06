let isTaskComplete = false;

function appendMessage(text, type) {
    const chatContainer = document.getElementById('chat-container');
    const messageDiv = document.createElement('div');
    messageDiv.className = `chat-message ${type}-message`;
    
    const bubbleDiv = document.createElement('div');
    bubbleDiv.className = 'message-bubble';
    bubbleDiv.textContent = text;
    
    messageDiv.appendChild(bubbleDiv);
    chatContainer.appendChild(messageDiv);
    
    chatContainer.scrollTop = chatContainer.scrollHeight;
}

async function sendMessage() {
    const input = document.getElementById('message-input');
    const message = input.value.trim();
    
    if (!message) return;
    
    appendMessage(message, 'user');
    input.value = '';
    
    try {
        const response = await fetch('/api/send_message', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message: message })
        });
        
        const data = await response.json();
        
        setTimeout(() => {
            appendMessage(data.response, 'ai');
            
            if (data.is_complete) {
                isTaskComplete = true;
                showFinishButton();
            }
        }, 500);
        
    } catch (error) {
        console.error('Error:', error);
        appendMessage('عذراً، حدث خطأ. يرجى المحاولة مرة أخرى.', 'ai');
    }
}

function showFinishButton() {
    const inputArea = document.getElementById('chat-input-area');
    
    if (!document.getElementById('finish-task-btn')) {
        const finishBtn = document.createElement('button');
        finishBtn.id = 'finish-task-btn';
        finishBtn.className = 'btn btn-primary finish-btn';
        finishBtn.textContent = 'إنهاء المهمة';
        finishBtn.onclick = finishTask;
        
        inputArea.parentNode.insertBefore(finishBtn, inputArea.nextSibling);
    }
}

async function finishTask() {
    const messages = document.querySelectorAll('.user-message .message-bubble');
    let description = '';
    
    messages.forEach(msg => {
        description += msg.textContent + ' ';
    });
    
    try {
        await fetch('/final-task', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ description: description.trim() })
        });
        
        window.location.href = '/final-task';
    } catch (error) {
        console.error('Error:', error);
        alert('حدث خطأ أثناء إنهاء المهمة');
    }
}

function loadExistingMessages() {
    if (typeof existingMessages !== 'undefined' && existingMessages.length > 0) {
        existingMessages.forEach(msg => {
            appendMessage(msg.text, msg.type);
        });
        
        const userMessageCount = existingMessages.filter(m => m.type === 'user').length;
        if (userMessageCount >= 3) {
            isTaskComplete = true;
            showFinishButton();
        }
    } else {
        appendMessage('مرحباً! أنا المساعد الذكي لإنشاء المهام. يرجى وصف تفاصيل المهمة بشكل كامل.', 'ai');
    }
}

document.addEventListener('DOMContentLoaded', function() {
    const input = document.getElementById('message-input');
    const sendBtn = document.getElementById('send-btn');
    
    if (input) {
        input.addEventListener('keypress', function(e) {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                sendMessage();
            }
        });
    }
    
    if (sendBtn) {
        sendBtn.addEventListener('click', sendMessage);
    }
    
    loadExistingMessages();
});
