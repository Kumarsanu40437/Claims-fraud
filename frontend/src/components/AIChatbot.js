import React, { useState, useRef, useEffect } from 'react';
import axios from 'axios';
import './AIChatbot.css';

const AIChatbot = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [isMinimized, setIsMinimized] = useState(false);
  const [sessionId, setSessionId] = useState(null);
  const [messages, setMessages] = useState([
    {
      id: 1,
      text: "Hello! I'm your AI Fraud Detection Assistant. I can help you analyze claims, explain fraud patterns, or answer common questions. How can I help?",
      sender: 'bot',
      timestamp: new Date()
    }
  ]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);
  const apiUrl = process.env.REACT_APP_API_URL || 'http://localhost:8000';

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const commonQuestions = [
    "What are the top fraud indicators?",
    "How does the risk scoring work?",
    "What is a fraud ring?",
    "How can I reduce fraud?",
    "Explain SHAP values",
    "What's the average claim amount?"
  ];

  const handleSendMessage = async () => {
    if (!inputValue.trim()) return;

    const userMessage = {
      id: messages.length + 1,
      text: inputValue,
      sender: 'user',
      timestamp: new Date()
    };

    setMessages([...messages, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      const response = await axios.post(`${apiUrl}/api/chat`, {
        message: inputValue,
        session_id: sessionId
      }, {
        headers: { 'Content-Type': 'application/json' }
      });

      if (!sessionId) {
        setSessionId(response.data.session_id);
      }

      const botMessage = {
        id: messages.length + 2,
        text: response.data.response || "I'm processing your request. Please try again.",
        sender: 'bot',
        timestamp: new Date()
      };

      setMessages(prev => [...prev, botMessage]);
    } catch (error) {
      // Fallback responses if API fails
      const fallbackResponses = {
        "fraud": "Fraud indicators include unusual claim patterns, multiple related claims, high amounts, and mismatched provider/claimant information.",
        "risk": "Risk scoring combines multiple factors: claim amount, claimant history, provider reputation, claim timing, and relationship patterns.",
        "ring": "A fraud ring is a group of people working together to submit fraudulent claims. They often share providers, doctors, or other relationships.",
        "reduce": "Reduce fraud by: 1) Verify claimant identity, 2) Check provider legitimacy, 3) Compare claim patterns, 4) Use AI analysis.",
        "shap": "SHAP values show which features most influenced our fraud prediction. Longer bars = more important for the decision.",
        "average": "Average claim amount is around $8,500. Claims above $15,000 get extra scrutiny.",
        "default": "I can help analyze fraud patterns, explain risk factors, answer questions about claims, or provide insights on fraud detection methods."
      };

      let response = fallbackResponses.default;
      for (const [key, value] of Object.entries(fallbackResponses)) {
        if (inputValue.toLowerCase().includes(key)) {
          response = value;
          break;
        }
      }

      const botMessage = {
        id: messages.length + 2,
        text: response,
        sender: 'bot',
        timestamp: new Date()
      };

      setMessages(prev => [...prev, botMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleQuestionClick = (question) => {
    setInputValue(question);
  };

  return (
    <>
      {/* Chat Toggle Button */}
      <div className="chatbot-toggle" onClick={() => {
        if (isMinimized) {
          setIsMinimized(false);
        } else {
          setIsOpen(!isOpen);
        }
      }}>
        <div className="chat-icon">Chat</div>
        <div className="chat-label">{isMinimized ? 'Open Chat' : 'AI Assistant'}</div>
      </div>

      {/* Chat Window */}
      {isOpen && !isMinimized && (
        <div className="chatbot-container">
          {/* Header */}
          <div className="chatbot-header">
            <h3>AI Fraud Detection Assistant</h3>
            <div className="header-buttons">
              <button className="minimize-btn" onClick={() => setIsMinimized(true)}>−</button>
              <button className="close-btn" onClick={() => setIsOpen(false)}>✕</button>
            </div>
          </div>

          {/* Messages */}
          <div className="chatbot-messages">
            {messages.map(msg => (
              <div key={msg.id} className={`message ${msg.sender}`}>
                <div className="message-avatar">
                  {msg.sender === 'bot' ? 'AI' : 'U'}
                </div>
                <div className="message-content">
                  <p>{msg.text}</p>
                  <span className="message-time">
                    {msg.timestamp.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                  </span>
                </div>
              </div>
            ))}
            {isLoading && (
              <div className="message bot">
                <div className="message-avatar">AI</div>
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

          {/* Common Questions */}
          {messages.length <= 1 && (
            <div className="common-questions">
              <p>Common questions:</p>
              <div className="questions-grid">
                {commonQuestions.map((q, idx) => (
                  <button
                    key={idx}
                    className="question-btn"
                    onClick={() => handleQuestionClick(q)}
                  >
                    {q}
                  </button>
                ))}
              </div>
            </div>
          )}

          {/* Input */}
          <div className="chatbot-input">
            <input
              type="text"
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && handleSendMessage()}
              placeholder="Ask me anything about fraud detection..."
              disabled={isLoading}
            />
            <button
              onClick={handleSendMessage}
              disabled={isLoading || !inputValue.trim()}
              className="send-btn"
            >
              {isLoading ? '...' : '➤'}
            </button>
          </div>
        </div>
      )}
    </>
  );
};

export default AIChatbot;
