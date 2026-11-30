import re

HEADER = (
    "Below is a programming problem and a {lang} solution that contains bugs. "
    "{task}\n\n"
)
SOLUTION_HEADER = "Below is a programming problem and a {lang} solution. {task}\n\n"
FIX_TASK = "The corrected solution follows, with the complete fixed code."
REVIEW_TASK = "A code review explaining the bugs follows."
TEST_TASK = "Additional test cases for the problem follow."
PLAN_TASK = "A step-by-step plan for fixing the bugs follows."
CHECK_TASK = "Additional test cases that check the solution follow."
REVIEW_TITLE = "Review"
PLAN_TITLE = "Plan"
TESTS_TITLE = "Additional test cases"
RESULT_TITLE = "Test result"

LANG_NAME = {"python3": "Python"}
FENCE = {"python3": "python"}

MAX_EXAMPLES_CHARS = 700
MIN_DEMO_EXPLANATION_CHARS = 30
EXPLANATION_OF_EXAMPLE = re.compile(r"\n\s*Explanation")
END_OF_WRITTEN_SECTION = re.compile(r"\n\s*###|\n\n\n|```")


def example_without_explanation(example_text):
    return EXPLANATION_OF_EXAMPLE.split(example_text)[0].strip()


def examples_block(task, examples_shown):
    examples = task.get("examples") or []
    if not examples:
        return ""
    examples_text = "\n\n".join(
        example_without_explanation(example) for example in examples[:examples_shown]
    )
    return "\n\n### Examples\n" + examples_text[:MAX_EXAMPLES_CHARS]


def problem_block(task, max_question_chars=None, examples_shown=2):
    question = task["question"].strip()
    if max_question_chars is not None and len(question) > max_question_chars:
        question = question[:max_question_chars].rstrip() + "\n[...]"
    return "### Problem\n" + question + examples_block(task, examples_shown)


def code_block(title, code, language):
    return f"### {title}\n```{FENCE[language]}\n" + code.strip("\n") + "\n```\n\n"


def text_section(title, body):
    return f"### {title}\n{body.strip()}\n\n"


def document_up_to_buggy_code(task, role_task, max_question_chars, examples_shown=2):
    language = task["language"]
    return (
        HEADER.format(lang=LANG_NAME[language], task=role_task)
        + problem_block(task, max_question_chars, examples_shown)
        + "\n\n"
        + code_block("Buggy code", task["buggy_code"], language)
    )


def fixer_doc(
    task,
    review=None,
    max_question_chars=None,
    tests=None,
    test_result=None,
    examples_shown=2,
    plan=None,
):
    document = document_up_to_buggy_code(
        task, FIX_TASK, max_question_chars, examples_shown
    )
    if review is not None:
        document += text_section(REVIEW_TITLE, review)
    if plan is not None:
        document += text_section(PLAN_TITLE, plan)
    if tests:
        document += text_section(TESTS_TITLE, tests)
    if test_result:
        document += text_section(RESULT_TITLE, test_result)
    return document + f"### Fixed code\n```{FENCE[task['language']]}\n"


def tester_doc(task, max_question_chars=None, examples_shown=2):
    return (
        document_up_to_buggy_code(task, TEST_TASK, max_question_chars, examples_shown)
        + f"### {TESTS_TITLE}\nInput:"
    )


def reviewer_doc(task, max_question_chars=None):
    return (
        document_up_to_buggy_code(task, REVIEW_TASK, max_question_chars)
        + f"### {REVIEW_TITLE}\n"
    )


def planner_doc(task, max_question_chars=None):
    return (
        document_up_to_buggy_code(task, PLAN_TASK, max_question_chars)
        + f"### {PLAN_TITLE}\n"
    )


def tester_of_fix_doc(task, code, max_question_chars=None, examples_shown=2):
    language = task["language"]
    return (
        SOLUTION_HEADER.format(lang=LANG_NAME[language], task=CHECK_TASK)
        + problem_block(task, max_question_chars, examples_shown)
        + "\n\n"
        + code_block("Solution", code, language)
        + f"### {TESTS_TITLE}\nInput:"
    )


def demo_written_test(demo):
    examples = (demo or {}).get("examples") or []
    if len(examples) < 2:
        return None
    second_example = example_without_explanation(examples[1])
    return second_example if second_example.startswith("Input:") else None


def fixer_prompt(
    task,
    demo=None,
    review=None,
    demo_review=None,
    max_question_chars=None,
    tests=None,
    demo_tests=None,
    test_result=None,
    demo_test_result=None,
    plan=None,
    demo_plan=None,
):
    worked_example = ""
    if demo is not None:
        worked_example = (
            fixer_doc(
                demo,
                review=demo_review,
                tests=demo_tests,
                test_result=demo_test_result,
                examples_shown=1 if demo_tests else 2,
                plan=demo_plan,
            )
            + demo["reference_code"].strip("\n")
            + "\n```\n\n\n"
        )
    return worked_example + fixer_doc(
        task,
        review=review,
        max_question_chars=max_question_chars,
        tests=tests,
        test_result=test_result,
        plan=plan,
    )


def tester_prompt(task, demo=None, max_question_chars=None):
    worked_example = ""
    demo_test = demo_written_test(demo)
    if demo_test is not None:
        worked_example = (
            tester_doc(demo, examples_shown=1) + demo_test[len("Input:") :] + "\n\n\n"
        )
    return worked_example + tester_doc(task, max_question_chars=max_question_chars)


def reviewer_prompt(task, demo=None, max_question_chars=None):
    worked_example = ""
    if demo is not None:
        worked_example = reviewer_doc(demo) + demo["bug_explanation"].strip() + "\n\n\n"
    return worked_example + reviewer_doc(task, max_question_chars=max_question_chars)


def planner_prompt(task, demo=None, max_question_chars=None):
    # DebugBench has no reference plans, so the Planner gets no worked example.
    return planner_doc(task, max_question_chars=max_question_chars)


def tester_of_fix_prompt(task, code, demo=None, max_question_chars=None):
    worked_example = ""
    demo_test = demo_written_test(demo)
    if demo_test is not None:
        worked_example = (
            tester_of_fix_doc(demo, demo["reference_code"], examples_shown=1)
            + demo_test[len("Input:") :]
            + "\n\n\n"
        )
    return worked_example + tester_of_fix_doc(
        task, code, max_question_chars=max_question_chars
    )


def extract_code(completion):
    return completion.split("```", 1)[0].strip("\n")


def extract_review(completion):
    return END_OF_WRITTEN_SECTION.split(completion, maxsplit=1)[0].strip()


def extract_plan(completion):
    return extract_review(completion)


def extract_tests(completion):
    return ("Input:" + END_OF_WRITTEN_SECTION.split(completion, maxsplit=1)[0]).strip()


def pick_demo(tasks):
    candidates = [
        task
        for task in tasks
        if task["dataset"] == "debugbench"
        and task["split"] == "train"
        and task["validation"].get("evaluable")
        and len(task["bug_explanation"]) > MIN_DEMO_EXPLANATION_CHARS
        and task["category"] != "multiple error"
    ]
    if not candidates:
        return None
    return min(
        candidates,
        key=lambda task: (
            len(task["question"])
            + len(task["buggy_code"])
            + len(task["reference_code"]),
            task["task_id"],
        ),
    )
