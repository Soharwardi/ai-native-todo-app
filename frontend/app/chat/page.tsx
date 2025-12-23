'use client';

import { useState, useRef, useEffect } from 'react';
import Link from 'next/link';
import { Button } from '@/components/ui/Button';
import { apiClient } from '@/lib/api';

interface Message {
  id: string;
  content: string;
  sender: 'user' | 'assistant';
  timestamp: string;
  tool_calls?: any[];
}

export default function ChatPage() {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: '1',
      content: 'Hello! I\'m your AI assistant for managing tasks. How can I help you today?',
      sender: 'assistant',
      timestamp: new Date().toISOString(),
    }
  ]);
  const [inputMessage, setInputMessage] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');
  const messagesEndRef = useRef<null | HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async () => {
    if (!inputMessage.trim() || isLoading) return;

    // Add user message to the chat
    const userMessage: Message = {
      id: Date.now().toString(),
      content: inputMessage,
      sender: 'user',
      timestamp: new Date().toISOString(),
    };

    setMessages(prev => [...prev, userMessage]);
    setInputMessage('');
    setIsLoading(true);
    setError('');

    try {
      // Call the backend API to process the message with the AI agent
      const response = await apiClient.request('/chat/agent/process', {
        method: 'POST',
        body: JSON.stringify({ message: inputMessage }),
      });

      if (response.success && response.data) {
        const assistantMessage: Message = {
          id: (Date.now() + 1).toString(),
          content: response.data.response,
          sender: 'assistant',
          timestamp: response.data.timestamp,
          tool_calls: response.data.tool_calls || [],
        };

        setMessages(prev => [...prev, assistantMessage]);
      } else {
        throw new Error(response.error || 'Failed to get response from AI');
      }
    } catch (err) {
      setError('Failed to send message. Please try again.');
      console.error('Chat error:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 flex flex-col">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16 items-center">
            <div className="flex items-center">
              <Link href="/" className="text-xl font-bold text-indigo-600">
                AI-Todo
              </Link>
              <nav className="ml-10 flex space-x-8">
                <Link href="/dashboard" className="text-gray-500 hover:text-gray-700 px-1 pt-1 text-sm font-medium">
                  Dashboard
                </Link>
                <Link href="/chat" className="text-indigo-600 border-b-2 border-indigo-600 px-1 pt-1 text-sm font-medium">
                  Chat
                </Link>
                <Link href="/profile" className="text-gray-500 hover:text-gray-700 px-1 pt-1 text-sm font-medium">
                  Profile
                </Link>
              </nav>
            </div>
            <div className="flex items-center">
              <span className="text-gray-700 mr-4">Welcome, User</span>
              <Button variant="outline" className="text-sm">
                Logout
              </Button>
            </div>
          </div>
        </div>
      </header>

      <main className="flex-grow flex flex-col max-w-4xl mx-auto w-full p-4">
        {/* Chat Container */}
        <div className="bg-white rounded-lg shadow-sm flex-grow flex flex-col">
          {/* Chat Messages */}
          <div className="flex-grow p-4 overflow-y-auto max-h-[calc(100vh-220px)]">
            <div className="space-y-4">
              {messages.map((message) => (
                <div
                  key={message.id}
                  className={`flex ${message.sender === 'user' ? 'justify-end' : 'justify-start'}`}
                >
                  <div
                    className={`max-w-[80%] rounded-lg px-4 py-2 ${
                      message.sender === 'user'
                        ? 'bg-indigo-600 text-white'
                        : 'bg-gray-200 text-gray-800'
                    }`}
                  >
                    <div className="whitespace-pre-wrap">{message.content}</div>
                    {message.tool_calls && message.tool_calls.length > 0 && (
                      <div className="mt-2 text-xs opacity-80">
                        {message.tool_calls.length} tool{message.tool_calls.length > 1 ? 's' : ''} executed
                      </div>
                    )}
                    <div className="text-xs opacity-70 mt-1">
                      {new Date(message.timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                    </div>
                  </div>
                </div>
              ))}
              {isLoading && (
                <div className="flex justify-start">
                  <div className="bg-gray-200 text-gray-800 rounded-lg px-4 py-2 max-w-[80%]">
                    <div className="flex items-center">
                      <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-gray-800 mr-2"></div>
                      <span>Thinking...</span>
                    </div>
                  </div>
                </div>
              )}
              <div ref={messagesEndRef} />
            </div>
          </div>

          {/* Input Area */}
          <div className="border-t border-gray-200 p-4">
            {error && (
              <div className="bg-red-50 text-red-700 p-2 rounded-md mb-2 text-sm">
                {error}
              </div>
            )}
            <div className="flex gap-2">
              <textarea
                value={inputMessage}
                onChange={(e) => setInputMessage(e.target.value)}
                onKeyPress={handleKeyPress}
                placeholder="Type your message here... (e.g., 'Add buy groceries', 'Show my tasks', 'Complete first task')"
                className="flex-grow border border-gray-300 rounded-md px-4 py-2 focus:ring-indigo-500 focus:border-indigo-500 resize-none"
                rows={2}
                disabled={isLoading}
              />
              <Button
                onClick={handleSendMessage}
                disabled={isLoading || !inputMessage.trim()}
                className="h-12"
              >
                Send
              </Button>
            </div>
            <div className="mt-2 text-xs text-gray-500">
              Try: "Add buy groceries", "Show my tasks", "Complete task 1", "Delete task 2"
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}