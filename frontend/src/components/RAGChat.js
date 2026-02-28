import React, { useState, useRef, useEffect } from 'react';
import { chatWithRAG } from '../services/api';
import './RAGChat.css';

function RAGChat() {
  const [messages, setMessages] = useState([
    {
      id: 1,
      type: 'bot',
      text: "🤖 Hi! I'm your Traffic AI Assistant. Ask me anything about traffic rules, violations, or predictions!",
    },
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;

    const userMessage = {
      id: messages.length + 1,
      type: 'user',
      text: input,
    };

    setMessages([...messages, userMessage]);
    setInput('');
    setLoading(true);

    try {
      const response = await chatWithRAG(input);
      const botMessage = {
        id: messages.length + 2,
        type: 'bot',
        text: response.response || "I'm having trouble processing that. Please try again.",
      };
      setMessages((prev) => [...prev, botMessage]);
    } catch (error) {
      const errorMessage = {
        id: messages.length + 2,
        type: 'bot',
        text: "Sorry, I encountered an error. Please make sure the backend is running and try again.",
      };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setLoading(false);
    }
  };

  const quickQuestions = [
    '🚨 What is the red light violation penalty?',
    '⚡ What are speeding fines?',
    '📊 How does traffic prediction work?',
    '🚗 How does vehicle detection work?',
  ];

  const handleQuickQuestion = async (question) => {
    setInput(question);
    const userMessage = {
      id: messages.length + 1,
      type: 'user',
      text: question,
    };

    setMessages([...messages, userMessage]);
    setLoading(true);

    try {
      const response = await chatWithRAG(question);
      const botMessage = {
        id: messages.length + 2,
        type: 'bot',
        text: response.response || "I'm having trouble processing that. Please try again.",
      };
      setMessages((prev) => [...prev, botMessage]);
    } catch (error) {
      const errorMessage = {
        id: messages.length + 2,
        type: 'bot',
        text: "Sorry, I encountered an error. Please make sure the backend is running and try again.",
      };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="rag-chat">
      <div className="chat-header">
        <h2>🤖 Traffic AI Assistant</h2>
        <p>Powered by RAG + GenAI (LangChain)</p>
      </div>

      <div className="chat-container">
        <div className="chat-messages">
          {messages.map((message) => (
            <div
              key={message.id}
              className={`message ${message.type === 'user' ? 'user-message' : 'bot-message'}`}
            >
              <div className="message-avatar">
                {message.type === 'user' ? '👤' : '🤖'}
              </div>
              <div className="message-content">
                <p>{message.text}</p>
              </div>
            </div>
          ))}
          {loading && (
            <div className="message bot-message">
              <div className="message-avatar">🤖</div>
              <div className="message-content">
                <div className="typing-indicator">
                  <span></span>
                  <span></span>
                  <span></span>
                </div>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        {messages.length <= 1 && (
          <div className="quick-questions">
            <h3>Quick Questions</h3>
            <div className="questions-grid">
              {quickQuestions.map((q, idx) => (
                <button
                  key={idx}
                  className="quick-btn"
                  onClick={() => handleQuickQuestion(q)}
                  disabled={loading}
                >
                  {q}
                </button>
              ))}
            </div>
          </div>
        )}
      </div>

      <form onSubmit={handleSendMessage} className="chat-form">
        <input
          type="text"
          placeholder="Ask me about traffic rules, violations, or predictions..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          disabled={loading}
        />
        <button type="submit" disabled={loading || !input.trim()}>
          {loading ? '⏳' : '📤'}
        </button>
      </form>

      <div className="rag-info">
        <p>
          💡 <strong>RAG System:</strong> This AI uses Retrieval-Augmented Generation to answer
          questions accurately based on traffic rules and system documentation.
        </p>
      </div>
    </div>
  );
}

export default RAGChat;
