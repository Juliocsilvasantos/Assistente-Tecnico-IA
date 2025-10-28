const sendBtn = document.getElementById('sendBtn');
const userInput = document.getElementById('userInput');
const chatMessages = document.getElementById('chatMessages');

// Função para adicionar mensagens na tela
function addMessage(text, sender) {
  const msgDiv = document.createElement('div');
  msgDiv.classList.add('message', sender === 'user' ? 'user-message' : 'ai-message');
  msgDiv.textContent = text;
  chatMessages.appendChild(msgDiv);
  chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Função para simular resposta da IA
async function getAIResponse(message) {
  // Aqui você pode conectar com a API da OpenAI.
  // Exemplo fictício:
  return new Promise(resolve => {
    setTimeout(() => {
      resolve("Esta é uma resposta simulada da Inteligência Artificial 😄");
    }, 1000);
  });
}

sendBtn.addEventListener('click', async () => {
  const message = userInput.value.trim();
  if (!message) return;

  addMessage(message, 'user');
  userInput.value = '';

  const aiResponse = await getAIResponse(message);
  addMessage(aiResponse, 'ai');
});

// Permitir enviar com Enter
userInput.addEventListener('keypress', e => {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault();
    sendBtn.click();
  }
});
