import unittest

from services import task_service


class TestTaskService(unittest.TestCase):

    def setUp(self):

        task_service.tasks.clear()
        task_service.next_task_id = 1

    def test_create_task(self):

        task = task_service.create_task(
            "Develop API",
            "Create endpoints",
            "High"
        )

        self.assertEqual(task["id"], 1)

        self.assertEqual(
            task["title"],
            "Develop API"
        )

        self.assertEqual(
            task["status"],
            "Pending"
        )

    def test_empty_title(self):

        with self.assertRaises(ValueError):

            task_service.create_task(
                "",
                "Description",
                "High"
            )

    def test_invalid_priority(self):

        with self.assertRaises(ValueError):

            task_service.create_task(
                "Develop API",
                "Description",
                "Invalid"
            )

    def test_complete_task(self):

        task = task_service.create_task(
            "Develop API",
            "Description",
            "High"
        )

        result = task_service.complete_task(
            task["id"]
        )

        self.assertEqual(
            result["status"],
            "Completed"
        )

    def test_delete_task(self):

        task = task_service.create_task(
            "Develop API",
            "Description",
            "High"
        )

        result = task_service.delete_task(
            task["id"]
        )

        self.assertTrue(result)

        self.assertEqual(
            len(task_service.get_all_tasks()),
            0
        )

    def test_empty_statistics(self):

        stats = task_service.get_task_statistics()

        self.assertEqual(
            stats["completion_rate"],
            0
        )

    def test_unique_task_ids(self):

        first = task_service.create_task(
            "First Task",
            "Description",
            "High"
        )

        second = task_service.create_task(
            "Second Task",
            "Description",
            "Low"
        )

        task_service.delete_task(first["id"])

        third = task_service.create_task(
            "Third Task",
            "Description",
            "Medium"
        )

        self.assertNotEqual(
            second["id"],
            third["id"]
        )

    def test_search_tasks(self):

        task_service.create_task(
            "Develop Python API",
            "Description",
            "High"
        )

        results = task_service.search_tasks(
            "python"
        )

        self.assertEqual(len(results), 1)


if __name__ == "__main__":

    unittest.main()