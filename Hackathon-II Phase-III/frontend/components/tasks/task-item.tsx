import { useState } from 'react';
import { Task } from '@/types';
import { Button } from '@/components/ui/button';
import { Card, CardContent } from '@/components/ui/card';
import { Modal } from '@/components/ui/modal';
import { TaskForm } from './task-form';
import { DeleteConfirmModal } from './delete-confirm-modal';

interface TaskItemProps {
  task: Task;
  onToggle: (taskId: string) => void;
  onUpdate: (updatedTask: Task) => void;
  onDelete: (taskId: string) => void;
}

export function TaskItem({ task, onToggle, onUpdate, onDelete }: TaskItemProps) {
  const [isEditing, setIsEditing] = useState(false);
  const [isDeleteConfirmOpen, setIsDeleteConfirmOpen] = useState(false);

  const handleUpdate = (updatedTask: Task) => {
    onUpdate(updatedTask);
    setIsEditing(false);
  };

  const handleDelete = () => {
    onDelete(task.id);
    setIsDeleteConfirmOpen(false);
  };

  return (
    <Card>
      <CardContent className="p-4">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 sm:gap-0">
          <div className="flex items-start sm:items-center gap-3 w-full sm:w-auto">
            <input
              type="checkbox"
              checked={task.completed}
              onChange={() => onToggle(task.id)}
              className="h-4 w-4 text-indigo-600 rounded focus:ring-indigo-500 mt-0.5 sm:mt-0 min-h-[20px] min-w-[20px]"
            />
            <div className={`min-w-0 flex-1 ${task.completed ? 'line-through text-gray-500' : 'text-gray-900'}`}>
              <p className="text-sm font-medium break-words">{task.title}</p>
              {task.description && (
                <p className="text-sm text-gray-500 break-words">{task.description}</p>
              )}
            </div>
          </div>
          <div className="flex space-x-2 flex-shrink-0">
            <Button
              variant="outline"
              size="sm"
              onClick={() => setIsEditing(true)}
            >
              Edit
            </Button>
            <Button
              variant="outline"
              size="sm"
              onClick={() => setIsDeleteConfirmOpen(true)}
            >
              Delete
            </Button>
          </div>
        </div>
      </CardContent>

      {/* Edit Task Modal */}
      <Modal
        isOpen={isEditing}
        onClose={() => setIsEditing(false)}
        title="Edit Task"
      >
        <TaskForm
          userId={task.userId}
          task={task}
          onComplete={handleUpdate}
          onCancel={() => setIsEditing(false)}
        />
      </Modal>

      {/* Delete Confirmation Modal */}
      <DeleteConfirmModal
        isOpen={isDeleteConfirmOpen}
        onClose={() => setIsDeleteConfirmOpen(false)}
        onConfirm={handleDelete}
        taskTitle={task.title}
      />
    </Card>
  );
}