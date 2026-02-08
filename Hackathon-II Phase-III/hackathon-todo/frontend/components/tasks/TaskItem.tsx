'use client';

import React from 'react';
import { Task } from '@/types';

interface TaskItemProps {
  task: Task;
  onToggleCompletion: (id: number, completed: boolean) => void;
  onEdit: (task: Task) => void;
  onDelete: (id: number) => void;
}

const TaskItem: React.FC<TaskItemProps> = ({ task, onToggleCompletion, onEdit, onDelete }) => {
  const handleToggle = () => {
    onToggleCompletion(task.id, task.completed);
  };

  const handleEdit = () => {
    onEdit(task);
  };

  const handleDelete = () => {
    onDelete(task.id);
  };

  return (
    <li className="py-4">
      <div className="flex items-center">
        <input
          id={`task-${task.id}`}
          type="checkbox"
          checked={task.completed}
          onChange={handleToggle}
          className="h-5 w-5 text-blue-600 focus:ring-blue-500 border-gray-300 rounded"
        />
        <label
          htmlFor={`task-${task.id}`}
          className={`ml-3 flex items-center min-w-0 flex-1 text-sm ${
            task.completed ? 'text-gray-500 line-through' : 'text-gray-900'
          }`}
        >
          <span className="truncate font-medium">{task.title}</span>
        </label>
        <div className="ml-4 flex-shrink-0 flex space-x-2">
          <button
            onClick={handleEdit}
            className="inline-flex items-center px-2.5 py-0.5 border border-transparent text-xs font-medium rounded text-blue-700 bg-blue-100 hover:bg-blue-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
          >
            Edit
          </button>
          <button
            onClick={handleDelete}
            className="inline-flex items-center px-2.5 py-0.5 border border-transparent text-xs font-medium rounded text-red-700 bg-red-100 hover:bg-red-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500"
          >
            Delete
          </button>
        </div>
      </div>
      {task.description && (
        <div className={`ml-8 mt-1 text-sm ${task.completed ? 'text-gray-400' : 'text-gray-500'}`}>
          {task.description}
        </div>
      )}
      <div className="ml-8 mt-1 text-xs text-gray-400">
        Created: {new Date(task.created_at).toLocaleDateString()}
        {task.completed && ` • Completed: ${new Date(task.updated_at).toLocaleDateString()}`}
      </div>
    </li>
  );
};

export default TaskItem;