import { useState, useRef, useEffect } from 'react';
import axios from 'axios';
import { FaMicrophone, FaMoon, FaSun } from 'react-icons/fa';

function ChatBox() {
  const [message, setMessage] = useState('');
  const [messages, setMessages] = useState([]);
  const [darkMode, setDarkMode] = useState(false);
  const [loading, setLoading] = useState(false);

  const chatEndRef = useRef(null);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const sendMessage = async () => {
    if (!message.trim()) return;

    const currentMessage = message;

    // ✅ clear input instantly
    setMessage('');

    const userMsg = {
      sender: 'user',
      text: currentMessage,
    };

    setMessages(prev => [...prev, userMsg]);
    setLoading(true);

    try {
      const res = await axios.post('http://127.0.0.1:5000/chat', {
        message: currentMessage,
      });

      const botMsg = {
        sender: 'bot',
        text: res.data?.answer || res.data?.reply || 'No response from server',
        confidence: res.data?.confidence,
      };

      setMessages(prev => [...prev, botMsg]);
    } catch (err) {
      console.log('API Error:', err);

      setMessages(prev => [
        ...prev,
        {
          sender: 'bot',
          text: 'Server Error',
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  // ✅ Enter key handler
  const handleKeyDown = e => {
    if (e.key === 'Enter') {
      e.preventDefault();
      sendMessage();
    }
  };

  return (
    <div className={darkMode ? 'app dark' : 'app'}>
      {/* Navbar */}
      <div className="navbar">
        <h2>Chatbot for FAQs</h2>

        <button
          className="theme-btn"
          onClick={() => setDarkMode(prev => !prev)}
        >
          {darkMode ? <FaSun /> : <FaMoon />}
        </button>
      </div>

      {/* Chat Box */}
      <div className="chat-box">
        {messages.map((msg, index) => (
          <div
            key={`${index}-${msg.sender}`}
            className={msg.sender === 'user' ? 'message user' : 'message bot'}
          >
            <p>{msg.text}</p>

            {/* {msg.confidence && (
              <span>Match: {(msg.confidence * 100).toFixed(0)}%</span>
            )} */}
          </div>
        ))}

        {loading && <div className="typing">Bot is typing...</div>}

        <div ref={chatEndRef} />
      </div>

      {/* Input Area */}
      <div className="input-area">
        <input
          value={message}
          onChange={e => setMessage(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="Ask anything..."
        />

        <button onClick={sendMessage}>Send</button>

        <button className="voice-btn">
          <FaMicrophone />
        </button>
      </div>
    </div>
  );
}

export default ChatBox;

