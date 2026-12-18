from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from django.test import TestCase, TransactionTestCase

from .data import FINANCIAL_QUESTIONS, QUESTIONS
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
        attempt = TestResult.objects.get()

        self.assertRedirects(response, f"/course/result/{attempt.pk}/")
        self.assertEqual(
            attempt.department,
            "Отдел информационной безопасности",
        )


class TestResultDepartmentMigrationTests(TransactionTestCase):
    migrate_from = [("core", "0002_event")]
    migrate_to = [("core", "0004_testresult_course_code")]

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
        self.assertEqual(
            TestResult.objects.get(pk=self.result_id).course_code,
            "foundations",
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


class FinancialCourseTests(TestCase):
    def test_financial_course_and_test_are_available(self):
        course_response = self.client.get("/finance-course/")
        test_response = self.client.get("/finance-course/test/")

        self.assertEqual(course_response.status_code, 200)
        self.assertContains(course_response, "Разделение обязанностей при платежах")
        self.assertEqual(test_response.status_code, 200)
        self.assertContains(test_response, "Как надёжнее организовать подготовку")
        self.assertEqual(len(test_response.context["questions"]), 5)

    def test_financial_submission_is_stored_and_reviewed_using_its_own_questions(self):
        data = {
            f"question_{question['id']}": question["correct"]
            for question in FINANCIAL_QUESTIONS
        }
        data["department"] = "Финансовый отдел"

        response = self.client.post("/finance-course/test/", data)
        attempt = TestResult.objects.get()

        self.assertEqual(response.status_code, 302)
        self.assertEqual(attempt.course_code, TestResult.CourseCode.FINANCIAL)
        self.assertEqual(attempt.answers.count(), len(FINANCIAL_QUESTIONS))
        self.assertEqual(attempt.events.count(), 1)
        self.assertIn("Финансовая кибербезопасность", attempt.events.get().message)

        result_response = self.client.get(f"/course/result/{attempt.pk}/")

        self.assertEqual(result_response.status_code, 200)
        self.assertContains(
            result_response,
            FINANCIAL_QUESTIONS[0]["text"],
        )
        self.assertNotContains(result_response, QUESTIONS[0]["text"])

    def test_financial_attempt_is_identified_in_results(self):
        TestResult.objects.create(
            course_code=TestResult.CourseCode.FINANCIAL,
            score=3,
            max_score=5,
            percent=60,
            grade="Удовлетворительно",
            passed=True,
        )

        response = self.client.get("/results/")

        self.assertContains(response, "Финансовая кибербезопасность компании")
