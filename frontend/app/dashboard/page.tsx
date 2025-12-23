'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import { Button } from '@/components/ui/Button';

// Define TypeScript interfaces
interface Task {
  id: number;
  description: string;
  completed: boolean;
  created_at: string;
  updated_at: string;
  user_id: number;
}

export default function DashboardPage() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [newTask, setNewTask] = useState('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  // Fetch tasks on component mount
  useEffect(() => {
    const fetchTasks = async () => {
      try {
        setLoading(true);
        // In a real app, we would call the API:
        // const response = await apiClient.getTasks();
        // if (response.success && response.data) {
        //   setTasks(response.data.tasks || []);
        // } else {
        //   setError(response.error || 'Failed to fetch tasks');
        // }
        
        // Mock data for now
        const mockTasks: Task[] = [
          {
            id: 1,
            description: 'Learn Next.js with App Router',
            completed: false,
            created_at: '2023-10-15T10:30:00Z',
            updated_at: '2023-10-15T10:30:00Z',
            user_id: 1
          },
          {
            id: 2,
            description: 'Implement task management API',
            completed: true,
            created_at: '2023-10-15T09:15:00Z',
            updated_at: '2023-10-15T11:45:00Z',
            user_id: 1
          }
        ];
        
        setTasks(mockTasks);
      } catch (err) {
        setError('Failed to load tasks');
      } finally {
        setLoading(false);
      }
    };
    
    fetchTasks();
  }, []);

  const addTask = async () => {
    if (!newTask.trim()) return;
    
    setLoading(true);
    try {
      // In a real app, this would call the backend API:
      // const response = await apiClient.createTask({ description: newTask });
      // if (response.success && response.data) {
      //   setTasks([response.data, ...tasks]);
      //   setNewTask('');
      // } else {
      //   setError(response.error || 'Failed to add task');
      //   return;
      // }
      
      // Mock implementation for now
      const newTaskObj: Task = {
        id: tasks.length + 1,
        description: newTask,
        completed: false,
        created_at: new Date().toISOString(),
        updated_at: new Date().toISOString(),
        user_id: 1
      };
      
      setTasks([newTaskObj, ...tasks]);
      setNewTask('');
    } catch (err) {
      setError('Failed to add task. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const toggleTaskCompletion = async (id: number) => {
    setLoading(true);
    try {
      // In a real app, this would call the backend API:
      // const response = await apiClient.partialUpdateTask(id, { completed: !tasks.find(t => t.id === id)?.completed });
      // if (response.success && response.data) {
      //   setTasks(tasks.map(task => 
      //     task.id === id ? response.data : task
      //   ));
      // } else {
      //   setError(response.error || 'Failed to update task');
      //   return;
      // }
      
      // Mock implementation for now
      setTasks(tasks.map(task => 
        task.id === id ? { ...task, completed: !task.completed } : task
      ));
    } catch (err) {
      setError('Failed to update task. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const deleteTask = async (id: number) => {
    setLoading(true);
    try {
      // In a real app, this would call the backend API:
      // const response = await apiClient.deleteTask(id);
      // if (response.success) {
      //   setTasks(tasks.filter(task => task.id !== id));
      // } else {
      //   setError(response.error || 'Failed to delete task');
      //   return;
      // }
      
      // Mock implementation for now
      setTasks(tasks.filter(task => task.id !== id));
    } catch (err) {
      setError('Failed to delete task. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  if (loading && tasks.length === 0) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading your tasks...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16 items-center">
            <div className="flex items-center">
              <Link href="/" className="text-xl font-bold text-indigo-600">
                AI-Todo
              </Link>
              <nav className="ml-10 flex space-x-8">
                <Link href="/dashboard" className="text-indigo-600 border-b-2 border-indigo-600 px-1 pt-1 text-sm font-medium">
                  Dashboard
                </Link>
                <Link href="/chat" className="text-gray-500 hover:text-gray-700 px-1 pt-1 text-sm font-medium">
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

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {error && (
          <div className="bg-red-50 text-red-700 p-3 rounded-md mb-6">
            {error}
          </div>
        )}

        {/* Stats Section */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <div className="bg-white p-6 rounded-lg shadow-sm">
            <h3 className="text-lg font-medium text-gray-900">Total Tasks</h3>
            <p className="text-3xl font-bold text-gray-900 mt-2">{tasks.length}</p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-sm">
            <h3 className="text-lg font-medium text-gray-900">Completed</h3>
            <p className="text-3xl font-bold text-gray-900 mt-2">
              {tasks.filter(t => t.completed).length}
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-sm">
            <h3 className="text-lg font-medium text-gray-900">Pending</h3>
            <p className="text-3xl font-bold text-gray-900 mt-2">
              {tasks.filter(t => !t.completed).length}
            </p>
          </div>
        </div>

        {/* Add Task Form */}
        <div className="bg-white p-6 rounded-lg shadow-sm mb-8">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Add New Task</h2>
          <div className="flex gap-2">
            <input
              type="text"
              value={newTask}
              onChange={(e) => setNewTask(e.target.value)}
              placeholder="What needs to be done?"
              className="flex-grow px-4 py-2 border border-gray-300 rounded-md focus:ring-indigo-500 focus:border-indigo-500"
              onKeyPress={(e) => e.key === 'Enter' && addTask()}
            />
            <Button onClick={addTask} disabled={loading || !newTask.trim()}>
              Add Task
            </Button>
          </div>
        </div>

        {/* Task List */}
        <div className="bg-white rounded-lg shadow-sm overflow-hidden">
          <div className="px-6 py-4 border-b border-gray-200">
            <h2 className="text-lg font-medium text-gray-900">Your Tasks</h2>
          </div>
          
          {tasks.length === 0 ? (
            <div className="p-12 text-center">
              <p className="text-gray-500">No tasks yet. Add a new task to get started!</p>
            </div>
          ) : (
            <ul className="divide-y divide-gray-200">
              {tasks.map((task) => (
                <li key={task.id} className="px-6 py-4">
                  <div className="flex items-center justify-between">
                    <div className="flex items-center">
                      <input
                        type="checkbox"
                        checked={task.completed}
                        onChange={() => toggleTaskCompletion(task.id)}
                        className="h-4 w-4 text-indigo-600 border-gray-300 rounded focus:ring-indigo-500"
                      />
                      <span
                        className={`ml-3 text-gray-700 ${task.completed ? 'line-through text-gray-400' : ''}`}
                      >
                        {task.description}
                      </span>
                    </div>
                    <div className="flex space-x-2">
                      <Button
                        variant="outline"
                        size="sm"
                        onClick={() => toggleTaskCompletion(task.id)}
                      >
                        {task.completed ? 'Undo' : 'Complete'}
                      </Button>
                      <Button
                        variant="outline"
                        size="sm"
                        onClick={() => deleteTask(task.id)}
                        className="text-red-600 hover:text-red-800"
                      >
                        Delete
                      </Button>
                    </div>
                  </div>
                </li>
              ))}
            </ul>
          )}
        </div>
      </main>
    </div>
  );
}