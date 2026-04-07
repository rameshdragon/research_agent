import React, { useState } from 'react';
import axios from 'axios';
import ReactMarkdown from 'react-markdown';

function App() {
  const [messages, setMessages] = useState([]);
  const [inputValue, setInputValue] = useState('');
  const [loading, setLoading] = useState(false);
  const [status, setStatus] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!inputValue.trim() || loading) return;

    const userMessage = inputValue.trim();
    setInputValue('');
    
    // Add user message
    setMessages(prev => [...prev, { role: 'user', content: userMessage }]);
    setLoading(true);
    setStatus('🔍 Searching the web for articles...');

    try {
      // Call backend API
      const response = await axios.post('http://localhost:8000/research', {
        query: userMessage
      });

      setStatus('');
      setLoading(false);

      // Add assistant response
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: response.data.report,
        metadata: {
          num_sources: response.data.num_sources,
          web_articles: response.data.web_articles,
          papers: response.data.papers
        }
      }]);

    } catch (error) {
      setLoading(false);
      setStatus('');
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: `Error: ${error.response?.data?.error || error.message || 'Failed to get response. Make sure the backend is running on http://localhost:8000'}`
      }]);
    }
  };

  return (
    <div className="chat-container">
      <div className="header">
        <h1>🤖 Research Agent</h1>
        <p>AI-powered research platform - Ask anything and get comprehensive reports with citations</p>
      </div>

      <div className="messages-container">
        {messages.length === 0 && (
          <div style={{ textAlign: 'center', padding: '40px', color: '#666' }}>
            <h2 style={{ marginBottom: '16px' }}>👋 Welcome to Research Agent!</h2>
            <p>Ask me any research question and I'll analyze web articles and academic papers to give you a comprehensive report.</p>
            <div style={{ marginTop: '24px' }}>
              <p style={{ fontWeight: 'bold', marginBottom: '12px' }}>Try asking:</p>
              <ul style={{ listStyle: 'none', marginTop: '12px' }}>
                <li style={{ margin: '8px 0' }}>• "What are the latest trends in quantum computing?"</li>
                <li style={{ margin: '8px 0' }}>• "Recent developments in artificial intelligence"</li>
                <li style={{ margin: '8px 0' }}>• "Climate change mitigation strategies"</li>
              </ul>
            </div>
          </div>
        )}

        {messages.map((message, index) => (
          <div key={index} className={`message ${message.role}`}>
            <div className="message-content">
              {message.role === 'user' ? (
                <p>{message.content}</p>
              ) : (
                <div className="report">
                  <ReactMarkdown>{message.content}</ReactMarkdown>
                  {message.metadata && (
                    <div style={{ marginTop: '16px', padding: '12px', background: '#f0f7ff', borderRadius: '8px', fontSize: '14px' }}>
                      <strong>📊 Sources analyzed:</strong> {message.metadata.num_sources} 
                      ({message.metadata.web_articles} articles + {message.metadata.papers} papers)
                    </div>
                  )}
                </div>
              )}
            </div>
          </div>
        ))}

        {loading && (
          <div className="message assistant">
            <div className="message-content">
              <div className="loading">
                <div className="loading-spinner"></div>
                <p style={{ marginTop: '16px', color: '#666' }}>{status}</p>
                <p style={{ fontSize: '12px', color: '#999', marginTop: '8px' }}>
                  This takes about 1 minute...
                </p>
              </div>
            </div>
          </div>
        )}
      </div>

      <div className="input-container">
        <form onSubmit={handleSubmit} className="input-form">
          <input
            type="text"
            value={inputValue}
            onChange={(e) => setInputValue(e.target.value)}
            placeholder="Ask a research question..."
            className="input-field"
            disabled={loading}
          />
          <button 
            type="submit" 
            className="send-button"
            disabled={loading || !inputValue.trim()}
          >
            {loading ? 'Researching...' : 'Send'}
          </button>
        </form>
      </div>
    </div>
  );
}

export default App;
