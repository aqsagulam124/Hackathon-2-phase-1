import unittest
from unittest.mock import patch
from src.services.task_repository import TaskRepository
from src.cli.main import main

class TestCli(unittest.TestCase):

    @patch('builtins.input')
    def test_add_task(self, mock_input):
        mock_input.side_effect = ['1', 'Test task', '6']
        
        task_repo = TaskRepository()
        
        with patch('src.cli.main.TaskRepository', return_value=task_repo):
            main()
        
        tasks = task_repo.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].description, 'Test task')

    @patch('builtins.input')
    @patch('builtins.print')
    def test_view_tasks(self, mock_print, mock_input):
        mock_input.side_effect = ['1', 'Test task 1', '1', 'Test task 2', '2', '6']

        task_repo = TaskRepository()

        with patch('src.cli.main.TaskRepository', return_value=task_repo):
            main()

        # The output is complex to check directly, so we'll check the calls to print
        # This is not a perfect test, but it's a start
        self.assertIn("ID: 1, Description: Test task 1, Status: Pending", [args[0] for args, kwargs in mock_print.call_args_list if args])
        self.assertIn("ID: 2, Description: Test task 2, Status: Pending", [args[0] for args, kwargs in mock_print.call_args_list if args])

    @patch('builtins.input')
    def test_mark_task_complete(self, mock_input):
        mock_input.side_effect = ['1', 'Test task', '3', '1', '6']

        task_repo = TaskRepository()

        with patch('src.cli.main.TaskRepository', return_value=task_repo):
            main()

        task = task_repo.get_task_by_id(1)
        self.assertTrue(task.is_complete)

    @patch('builtins.input')
    def test_update_task(self, mock_input):
        mock_input.side_effect = ['1', 'Test task', '4', '1', 'Updated task', '6']

        task_repo = TaskRepository()

        with patch('src.cli.main.TaskRepository', return_value=task_repo):
            main()

        task = task_repo.get_task_by_id(1)
        self.assertEqual(task.description, 'Updated task')

    @patch('builtins.input')
    def test_delete_task(self, mock_input):
        mock_input.side_effect = ['1', 'Test task', '5', '1', '6']

        task_repo = TaskRepository()

        with patch('src.cli.main.TaskRepository', return_value=task_repo):
            main()

        tasks = task_repo.get_all_tasks()
        self.assertEqual(len(tasks), 0)

if __name__ == '__main__':
    unittest.main()
