from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskViewTests(TestCase):
    def test_empty_state(self):
        r = self.client.get(reverse("task_list"))
        self.assertContains(r, "My To-Do List")
        self.assertContains(r, "No tasks available")

    def test_create_task(self):
        r = self.client.post(
            reverse("task_create"), {"title": "Buy milk", "description": "2 litres"}
        )
        self.assertRedirects(r, reverse("task_list"))
        self.assertEqual(Task.objects.count(), 1)
        self.assertContains(self.client.get(reverse("task_list")), "Buy milk")

    def test_blank_title_rejected(self):
        r = self.client.post(reverse("task_create"), {"title": "   ", "description": ""})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(Task.objects.count(), 0)

    def test_update_task(self):
        t = Task.objects.create(title="Old", description="x")
        self.client.post(reverse("task_update", args=[t.pk]), {"title": "New", "description": "y"})
        t.refresh_from_db()
        self.assertEqual((t.title, t.description), ("New", "y"))

    def test_toggle_requires_post(self):
        t = Task.objects.create(title="T")
        self.assertEqual(self.client.get(reverse("task_toggle", args=[t.pk])).status_code, 405)
        self.client.post(reverse("task_toggle", args=[t.pk]))
        t.refresh_from_db()
        self.assertTrue(t.completed)
        self.client.post(reverse("task_toggle", args=[t.pk]))
        t.refresh_from_db()
        self.assertFalse(t.completed)

    def test_delete_task(self):
        t = Task.objects.create(title="Gone")
        # GET only shows confirmation, does not delete
        self.client.get(reverse("task_delete", args=[t.pk]))
        self.assertEqual(Task.objects.count(), 1)
        self.client.post(reverse("task_delete", args=[t.pk]))
        self.assertEqual(Task.objects.count(), 0)

    def test_completed_and_pending_rendered_differently(self):
        Task.objects.create(title="A", completed=True)
        Task.objects.create(title="B", completed=False)
        r = self.client.get(reverse("task_list"))
        self.assertContains(r, "class=\"completed\"")
        self.assertContains(r, "class=\"pending\"")

    def test_csrf_enforced(self):
        from django.test import Client
        c = Client(enforce_csrf_checks=True)
        r = c.post(reverse("task_create"), {"title": "x"})
        self.assertEqual(r.status_code, 403)
