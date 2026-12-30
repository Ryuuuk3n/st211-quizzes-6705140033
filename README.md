# ST211 – Software Testing Laboratory & Quizzes

## Student Information

| Information | Details |
|---|---|
| Student Name | Phyo Thant Kyaw |
| Student ID | 6705140033 |
| Course | ST211 – Software Testing |
| GitHub Username | Ryuuuk3n |
| Repository | st211-quizzes-6705140033 |

## Repository Overview

This repository contains my laboratory exercises, quizzes, programming assignments, and practical activities for the ST211 Software Testing course.

The main purpose of this repository is to demonstrate my understanding of software testing principles, automated testing techniques, test case design, and software quality assurance through practical Python programming exercises.

## Repository Structure

| Directory | Description |
|---|---|
| `Coverage_lab/` | Code coverage and test completeness exercises. |
| `Fixture_lab/` | Test fixtures, test setup, and reusable testing resources. |
| `Skeleton/` | Starter code and structured testing exercises. |
| `assert_lab/` | Python assertions and expected result verification. |
| `lab04-TeamGeist/` | Collaborative laboratory assignment for TeamGeist. |
| `param-lab/` | Parameterized testing using multiple input values. |
| `quiz-01/` | Quiz 01 programming and testing exercises. |
| `testing_lab/` | Fundamental software testing exercises. |

## Laboratory Details

### 1. Coverage Lab

This laboratory focuses on understanding code coverage and evaluating the effectiveness of automated test cases.

Topics include:

- Statement and branch coverage.
- Identifying untested code.
- Comparing weak and comprehensive test cases.
- Testing different input conditions.
- Improving test completeness.
- Evaluating test coverage results.

### 2. Fixture Lab

This laboratory explores the use of fixtures to prepare reusable testing environments and manage test dependencies.

Topics include:

- Creating pytest fixtures.
- Using `conftest.py`.
- Test setup and teardown.
- Sharing resources between test functions.
- Testing banking operations such as deposits and withdrawals.
- Improving test organization and maintainability.

### 3. Skeleton

This directory contains starter code and structured programming exercises used as a foundation for implementing software functionality and automated tests.

The objective is to understand existing code structures, complete required implementations, and verify program behavior through testing.

### 4. Assertion Lab

This laboratory introduces assertions as a fundamental technique for verifying program correctness.

Topics include:

- Python `assert` statements.
- Comparing actual and expected results.
- Validating program behavior.
- Detecting incorrect outputs.
- Understanding assertion failures.

### 5. Lab 04 – TeamGeist

This directory contains collaborative laboratory work completed as part of TeamGeist.

The activity focuses on applying software testing concepts in a team environment, organizing shared code, and developing practical problem-solving skills through collaboration.

### 6. Parameterized Testing Lab

This laboratory focuses on executing the same test logic with different input values and expected results.

Topics include:

- Parameterized test cases.
- Using `pytest.mark.parametrize`.
- Testing multiple input combinations.
- Reducing duplicated test code.
- Improving test efficiency and readability.
- Evaluating normal and boundary conditions.

### 7. Quiz 01

This directory contains programming and testing exercises associated with the first course quiz.

The exercises provide practice in applying software testing concepts and verifying program correctness.

### 8. Testing Lab

This laboratory introduces fundamental software testing techniques and automated test development.

Topics include:

- Unit testing.
- Test case design.
- Expected and actual results.
- Positive and negative testing.
- Identifying software defects.
- Running automated tests.

## Technologies and Tools

- **Python** – Main programming language.
- **Pytest** – Automated testing framework.
- **Coverage.py** – Code coverage measurement.
- **Pytest-cov** – Coverage integration with pytest.
- **Git** – Version control.
- **GitHub** – Repository hosting and assignment management.

## Installation and Setup

### Prerequisites

Ensure that the following tools are installed:

- Python 3
- pip
- Git

### Clone the Repository

```bash
git clone https://github.com/Ryuuuk3n/st211-quizzes-6705140033.git
```

Navigate to the repository:

```bash
cd st211-quizzes-6705140033
```

Install the testing dependencies:

```bash
pip install pytest pytest-cov coverage
```

## Running Tests

Navigate to the required laboratory directory before executing its tests.

For example:

```bash
cd Coverage_lab
```

Run the automated tests:

```bash
python -m pytest
```

Run tests with detailed output:

```bash
python -m pytest -v
```

Generate a coverage report:

```bash
python -m pytest --cov=. --cov-report=term-missing
```

Generate an HTML coverage report:

```bash
python -m pytest --cov=. --cov-report=html
```

The generated HTML coverage report can be viewed by opening `htmlcov/index.html` in a web browser.

## Software Testing Concepts

Throughout these laboratory exercises, the following software testing concepts are explored:

- Unit testing
- Automated testing
- Assertion-based testing
- Test fixtures
- Parameterized testing
- Code coverage
- Boundary value analysis
- Positive and negative testing
- Test case design
- Software defect identification
- Test maintainability
- Software quality assurance

## Learning Objectives

As a student taking this class, my main learning objectives are to:

1. Develop a better understanding of fundamental software testing concepts and principles.
2. Learn how to design, write, and execute automated test cases using Python and Pytest.
3. Improve my ability to identify software defects, debug errors, and verify program correctness.
4. Gain practical experience with assertions, test fixtures, and parameterized testing.
5. Understand how to measure code coverage and improve the effectiveness of my test cases.
6. Learn how to test software under different conditions, including valid inputs, invalid inputs, and boundary cases.
7. Improve my programming, problem-solving, and analytical thinking skills through practical laboratory exercises.
8. Develop my ability to use Git and GitHub for version control, assignment management, and team collaboration.
9. Understand the importance of software quality, reliability, and maintainability in software development.
10. Apply the knowledge and practical skills gained from this class to my future academic projects and professional career in software development.


## Author

**Phyo Thant Kyaw**

Student ID: 6705140033

GitHub: [Ryuuuk3n](https://github.com/Ryuuuk3n)

---

*ST211 – Software Testing | Laboratory and Quiz Repository*
