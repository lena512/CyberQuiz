from django.db import DatabaseError, transaction
from django.shortcuts import get_object_or_404, redirect, render

from .data import (
    COURSE,
    COURSE_TOPICS,
    FINANCIAL_COURSE,
    FINANCIAL_COURSE_TOPICS,
    FINANCIAL_QUESTIONS,
    QUESTIONS,
    calculate_result,
    get_public_questions,
)
from .models import Event, TestResult, UserAnswer

COURSES = {
    TestResult.CourseCode.FOUNDATIONS: {
        "course": COURSE,
        "topics": COURSE_TOPICS,
        "questions": QUESTIONS,
        "course_url": "course",
        "test_url": "test",
    },
    TestResult.CourseCode.FINANCIAL: {
        "course": FINANCIAL_COURSE,
        "topics": FINANCIAL_COURSE_TOPICS,
        "questions": FINANCIAL_QUESTIONS,
        "course_url": "finance_course",
        "test_url": "finance_test",
    },
}


def index(request):
    """Главная страница проекта."""
    return render(
        request,
        "core/index.html",
        {
            "course": COURSE,
            "financial_course": FINANCIAL_COURSE,
        }
    )


def course(request, course_code=TestResult.CourseCode.FOUNDATIONS):
    """Страница с теоретическими материалами курса."""
    course_data = COURSES[course_code]
    context = {
        "course": course_data["course"],
        "topics": course_data["topics"],
        "question_count": len(course_data["questions"]),
        "course_url": course_data["course_url"],
        "test_url": course_data["test_url"],
    }

    return render(request, "core/course.html", context)


def test_view(request, course_code=TestResult.CourseCode.FOUNDATIONS):
    """Страница тестирования и сохранение попытки в базе данных."""
    course_data = COURSES[course_code]
    questions = course_data["questions"]
    course = course_data["course"]
    passing_score = (len(questions) * 3 + 4) // 5

    if request.method == "GET":
        context = {
            "course": course,
            "questions": get_public_questions(questions),
            "course_url": course_data["course_url"],
            "question_count": len(questions),
            "passing_score": passing_score,
        }

        return render(request, "core/test.html", context)

    if request.method == "POST":
        department = request.POST.get("department", "").strip()
        if not department or len(department) > 100:
            return render(
                request,
                "core/access_denied.html",
                {
                    "message": (
                        "Укажите подразделение сотрудника "
                        "(не более 100 символов)."
                    )
                },
                status=400,
            )

        answers = {}

        # Получаем ответы и проверяем заполнение каждого вопроса
        for question in questions:
            question_id = str(question["id"])
            answer = request.POST.get(f"question_{question_id}", "")

            valid_answers = {
                option["value"] for option in question["options"]
            }

            if answer not in valid_answers:
                return render(
                    request,
                    "core/access_denied.html",
                    {
                        "message": (
                            "Не удалось отправить тест. "
                            "Ответьте на все вопросы и попробуйте ещё раз."
                        )
                    },
                    status=400,
                )

            answers[question_id] = answer

        # Проверяем ответы и рассчитываем результат
        result_data = calculate_result(answers, questions)

        # Сохраняем попытку и ответы пользователя в базе данных.
        # Транзакция не даёт записать попытку без её ответов.
        try:
            with transaction.atomic():
                attempt = TestResult.objects.create(
                    course_code=course_code,
                    department=department,
                    score=result_data["correct_count"],
                    max_score=result_data["total_questions"],
                    percent=result_data["percentage"],
                    grade=result_data["grade"],
                    passed=result_data["passed"],
                )

                UserAnswer.objects.bulk_create([
                    UserAnswer(
                        test_result=attempt,
                        question_id=question["id"],
                        selected_option=answers[str(question["id"])],
                        is_correct=(
                            answers[str(question["id"])] == question["correct"]
                        ),
                    )
                    for question in questions
                ])

                Event.objects.create(
                    test_result=attempt,
                    message=(
                        f"Курс «{course['title']}», попытка №{attempt.pk}: "
                        f"{attempt.score} из {attempt.max_score}, "
                        f"оценка «{attempt.grade}»"
                    ),
                )

        except DatabaseError:
            return render(
                request,
                "core/access_denied.html",
                {
                    "message": (
                        "Не удалось сохранить результат тестирования. "
                        "Попробуйте повторить попытку позже."
                    )
                },
                status=500,
            )

        return redirect("result", pk=attempt.pk)

    return redirect(course_data["course_url"])


def results(request):
    """Список всех попыток тестирования, сохранённых в базе данных."""
    attempts = TestResult.objects.all()
    status_filter = request.GET.get("status", "")

    if status_filter == "passed":
        attempts = attempts.filter(passed=True)
    elif status_filter == "failed":
        attempts = attempts.filter(passed=False)

    context = {
        "course": COURSE,
        "attempts": attempts,
        "status_filter": status_filter,
    }

    return render(request, "core/results.html", context)


def events(request):
    """Экран уведомлений о событиях системы."""
    event_list = Event.objects.select_related("test_result").all()

    context = {
        "course": COURSE,
        "events": event_list,
    }

    return render(request, "core/events.html", context)


def result(request, pk):
    """Карточка одной попытки тестирования, прочитанная из базы данных."""
    attempt = get_object_or_404(
        TestResult.objects.prefetch_related("answers"),
        pk=pk,
    )

    course_data = COURSES[attempt.course_code]
    questions = {
        question["id"]: question
        for question in course_data["questions"]
    }

    answers = [
        {
            "number": answer.question_id,
            "text": questions.get(answer.question_id, {}).get("text", ""),
            "is_correct": answer.is_correct,
        }
        for answer in attempt.answers.all()
    ]

    context = {
        "course": course_data["course"],
        "attempt": attempt,
        "answers": answers,
    }

    return render(request, "core/result.html", context)


def access_denied(request):
    """Страница обработки отказа в выполнении действия."""
    context = {
        "message": (
            "Доступ к запрошенному действию запрещён. "
            "Вернитесь к курсу и повторите попытку."
        )
    }

    return render(
        request,
        "core/access_denied.html",
        context,
        status=403,
    )
