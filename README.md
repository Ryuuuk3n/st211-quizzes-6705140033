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

This repository contains my laboratory exercises, quizzes, programming assignments, and practical activities completed throughout this class.

The main purpose of this repository is to document my learning progress and demonstrate my understanding of software testing principles, automated testing techniques, test case design, and software quality assurance through practical Python programming exercises.

Through these activities, I aim to improve my programming skills, understand different testing methodologies, and develop practical experience in identifying software defects and verifying program correctness.

## Repository Structure

| Directory | Description |
|---|---|
| `Coverage_lab/` | Code coverage analysis and test completeness exercises. |
| `Fixture_lab/` | Test fixtures, test setup, and reusable testing resources. |
| `Skeleton/` | Starter code and structured programming exercises. |
| `assert_lab/` | Python assertions and expected result verification. |
| `lab04-TeamGeist/` | Collaborative laboratory assignment with TeamGeist. |
| `param-lab/` | Parameterized testing using multiple input values. |
| `quiz-01/` | Quiz 01 programming and testing exercises. |
| `testing_lab/` | Fundamental software testing exercises. |
| `roman_numerals/` | Roman numeral conversion and automated testing exercises. |

## Laboratory Details

### 1. Coverage Lab

This laboratory focuses on understanding code coverage and evaluating the effectiveness of automated test cases. It provides practical experience in identifying untested sections of code and improving test completeness.

Topics include:

- Statement and branch coverage.
- Identifying untested sections of source code.
- Comparing weak and comprehensive test cases.
- Testing different input conditions.
- Measuring code coverage.
- Improving test completeness.
- Analyzing and interpreting coverage reports.
- Understanding the relationship between code coverage and software quality.

### 2. Fixture Lab

This laboratory explores the use of fixtures to prepare reusable testing environments and manage test dependencies efficiently.

Topics include:

- Creating and using pytest fixtures.
- Understanding the purpose of `conftest.py`.
- Test setup and teardown.
- Sharing resources between test functions.
- Testing banking operations such as deposits and withdrawals.
- Reducing duplicated test preparation code.
- Improving test organization and maintainability.
- Understanding test independence.

### 3. Skeleton

This directory contains starter code and structured programming exercises used as a foundation for implementing software functionality and automated tests.

Topics include:

- Understanding existing source code structures.
- Completing required programming implementations.
- Organizing Python modules and test files.
- Developing functionality based on requirements.
- Verifying program behavior through testing.
- Practicing structured software development.

### 4. Assertion Lab

This laboratory introduces assertions as a fundamental technique for verifying program correctness and identifying unexpected results.

Topics include:

- Understanding Python `assert` statements.
- Comparing actual and expected results.
- Validating program behavior.
- Detecting incorrect outputs.
- Understanding assertion failures.
- Testing logical conditions.
- Writing clear and meaningful assertions.
- Improving debugging and problem-solving skills.

### 5. Lab 04 – TeamGeist

This directory contains collaborative laboratory work completed as part of TeamGeist.

The activity focuses on applying software testing concepts in a team environment, organizing shared code, and developing practical problem-solving skills through collaboration.

Topics include:

- Collaborative software development.
- Team-based software testing.
- Organizing and maintaining shared source code.
- Using Git and GitHub for collaboration.
- Reviewing and verifying program functionality.
- Communicating with team members.
- Managing individual responsibilities within a team.
- Developing teamwork and problem-solving skills.

### 6. Parameterized Testing Lab

This laboratory focuses on executing the same test logic with different input values and expected results.

Topics include:

- Understanding parameterized testing.
- Using `pytest.mark.parametrize`.
- Testing multiple input combinations.
- Reducing duplicated test code.
- Improving test efficiency and readability.
- Testing valid and invalid inputs.
- Evaluating normal and boundary conditions.
- Developing reusable and maintainable test cases.

### 7. Quiz 01

This directory contains programming and testing exercises associated with the first quiz of the ST211 Software Testing class.

The exercises provide an opportunity to apply the knowledge gained during class and demonstrate my understanding of fundamental software testing concepts.

Topics include:

- Applying software testing principles.
- Understanding programming requirements.
- Designing appropriate test cases.
- Verifying expected program behavior.
- Identifying incorrect results.
- Practicing independent problem-solving.

### 8. Testing Lab

This laboratory introduces fundamental software testing techniques and automated test development.

Topics include:

- Understanding unit testing fundamentals.
- Designing and implementing test cases.
- Comparing expected and actual results.
- Positive and negative testing.
- Identifying software defects.
- Testing different input conditions.
- Running automated tests using Pytest.
- Understanding test execution results.
- Improving software reliability.

### 9. Roman Numerals Lab

This laboratory focuses on applying software testing techniques to Roman numeral conversion. The objective is to verify the correctness and reliability of conversion logic through systematic test case design.

Topics include:

- Understanding Roman numeral conversion rules.
- Working with numerical and Roman numeral representations.
- Writing automated unit tests.
- Verifying expected conversion results.
- Testing different numerical values.
- Evaluating normal and boundary conditions.
- Handling invalid inputs.
- Identifying and correcting logical errors.
- Improving test completeness and software reliability.

## Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Main programming language used for laboratory exercises. |
| Pytest | Framework for writing and executing automated tests. |
| Coverage.py | Measuring source code coverage. |
| Pytest-cov | Integrating coverage measurement with Pytest. |
| Git | Managing source code and version history. |
| GitHub | Hosting laboratory exercises, quizzes, and assignments. |

## Installation and Setup

### Prerequisites

The following tools are required to run the Python laboratory exercises:

- Python 3
- pip
- Git

### Clone the Repository

Clone this repository using the following command:

```bash
git clone https://github.com/Ryuuuk3n/st211-quizzes-6705140033.git
```

Navigate to the repository directory:

```bash
cd st211-quizzes-6705140033
```

### Install Dependencies

Install the required Python testing packages:

```bash
python -m pip install pytest pytest-cov coverage
```

## Running Tests

Navigate to the corresponding laboratory directory before executing its test cases.

For example:

```bash
cd Coverage_lab
```

### Run Automated Tests

```bash
python -m pytest
```

### Run Tests with Detailed Output

```bash
python -m pytest -v
```

This command displays individual test names and their execution results.

### Run a Specific Test File

```bash
python -m pytest test_access_complete.py -v
```

### Generate a Code Coverage Report

```bash
python -m pytest --cov=. --cov-report=term-missing
```

This command displays code coverage results and identifies lines that are not covered by the executed tests.

### Generate an HTML Coverage Report

```bash
python -m pytest --cov=. --cov-report=html
```

The generated HTML coverage report can be viewed by opening:

```text
htmlcov/index.html
```

### Run Roman Numeral Tests

From the root directory of the repository:

```bash
cd roman_numerals
python -m pytest -v
```

The available test commands may vary depending on the structure and requirements of each laboratory exercise.

## Software Testing Concepts

Throughout the laboratory exercises and quizzes, the following software testing concepts are explored:

- Unit testing
- Automated testing
- Assertion-based testing
- Test fixtures
- Parameterized testing
- Statement coverage
- Branch coverage
- Code coverage analysis
- Boundary value analysis
- Positive and negative testing
- Input validation
- Test case design
- Software defect identification
- Debugging and error handling
- Test reusability
- Test maintainability
- Software quality assurance
- Collaborative software development

## Author

**Phyo Thant Kyaw**

- **Student ID:** 6705140033
- **Course:** ST211 – Software Testing
- **GitHub:** [Ryuuuk3n](https://github.com/Ryuuuk3n)

---

*ST211 – Software Testing | Academic Laboratory and Quiz Repository*
