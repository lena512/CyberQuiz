from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from django.test import TestCase, TransactionTestCase

from .data import QUESTIONS
from .models import TestResult


class TestResultDepartmentTests(TestCase):
    def test_default_department_is_used_for_existing_style_records(self):
        result = TestResult.objects.create(
            score=5,
            max_score=5,
            percent=100,
            grade="Отлично",
            passed=True,
        )

        self.assertEqual(result.department, "Не указано")

    def test_department_is_saved(self):
        result = TestResult.objects.create(
            department="Отдел ИБ",
            score=4,
            max_score=5,
            percent=80,
            grade="Хорошо",
            passed=True,
        )

        self.assertEqual(
            TestResult.objects.get(pk=result.pk).department,
            "Отдел ИБ",
        )

    def test_test_submission_requires_department(self):
        response = self.client.post(
            "/course/test/",
            {
                f"question_{question['id']}": question["correct"]
                for question in QUESTIONS
            },
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(TestResult.objects.count(), 0)

    def test_test_submission_saves_department(self):
        data = {
            f"question_{question['id']}": question["correct"]
            for question in QUESTIONS
        }
        data["department"] = "Отдел информационной безопасности"

        response = self.client.post("/course/test/", data)

        self.assertRedirects(response, "/course/result/1/")
        self.assertEqual(
            TestResult.objects.get().department,
            "Отдел информационной безопасности",
        )


class TestResultDepartmentMigrationTests(TransactionTestCase):
    migrate_from = [("core", "0002_event")]
    migrate_to = [("core", "0003_testresult_department")]

    def setUp(self):
        executor = MigrationExecutor(connection)
        executor.migrate(self.migrate_from)
        old_apps = executor.loader.project_state(self.migrate_from).apps
        OldTestResult = old_apps.get_model("core", "TestResult")
        self.result_id = OldTestResult.objects.create(
            score=4,
            max_score=5,
            percent=80,
            grade="Хорошо",
            passed=True,
        ).pk

        executor = MigrationExecutor(connection)
        executor.migrate(self.migrate_to)
        self.apps = executor.loader.project_state(self.migrate_to).apps

    def tearDown(self):
        executor = MigrationExecutor(connection)
        executor.migrate(executor.loader.graph.leaf_nodes())
        super().tearDown()

    def test_existing_result_gets_default_department(self):
        TestResult = self.apps.get_model("core", "TestResult")

        self.assertEqual(
            TestResult.objects.get(pk=self.result_id).department,
            "Не указано",
        )


class ResultsStatusFilterTests(TestCase):
    def setUp(self):
        TestResult.objects.create(
            department="Отдел ИБ",
            score=5,
            max_score=5,
            percent=100,
            grade="Отлично",
            passed=True,
        )
        TestResult.objects.create(
            department="Отдел кадров",
            score=2,
            max_score=5,
            percent=40,
            grade="Неудовлетворительно",
            passed=False,
        )

    def test_passed_filter_returns_only_passed_attempts(self):
        response = self.client.get("/results/?status=passed")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["attempts"]), 1)
        self.assertTrue(response.context["attempts"][0].passed)

    def test_failed_filter_returns_only_failed_attempts(self):
        response = self.client.get("/results/?status=failed")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context["attempts"]), 1)
        self.assertFalse(response.context["attempts"][0].passed)
