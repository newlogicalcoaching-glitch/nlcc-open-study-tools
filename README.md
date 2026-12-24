# NLCC Open Study Tools

Open-source study tools for law entrance students: MCQ practice, revision planning and legal-awareness resources maintained by NLCC Classes Aligarh.

## About this project

NLCC Open Study Tools is a small, free and open-source collection of study aids for students preparing for law entrance examinations. The aim is to make short, focused practice and revision planning accessible to any student, without accounts, subscriptions or paid software.

## Maintainer

This project is maintained by **Advocate Mohd Nasar Kazim** and **NLCC Classes Aligarh**.

## Available now

- `quiz.py` — a dependency-free multiple-choice question (MCQ) practice tool that runs in the terminal with Python 3. It presents sample legal-awareness and general-knowledge questions, checks each answer, explains the correct answer and reports a final score.
- `test_quiz.py` — basic automated tests for the quiz logic, using Python's built-in `unittest` framework.

## Planned features

- A larger, topic-wise question bank (for example, the Indian Constitution, legal reasoning, English and current affairs).
- Revision-planning helpers, such as a simple spaced-repetition schedule.
- Additional legal-awareness notes and practice sets.
- Options to shuffle questions and to practise by topic.

Planned features are ideas for future development; they are not yet available.

## Getting started

You need Python 3. Clone or download this repository, then run:

```bash
python quiz.py
```

To run the tests:

```bash
python -m unittest
```

No third-party packages are required.

## Contributing

Contributions are welcome. Useful contributions include new practice questions with a clear explanation and a reliable source, corrections to existing questions, small improvements to the tools, and documentation fixes.

1. Fork this repository and create a branch for your change.
2. Keep changes small and focused, and add or update tests where practical.
3. Check that `python -m unittest` passes.
4. Open a pull request explaining what you changed and why.

Please do not include copyrighted question papers or material you do not have the right to share.

## Reporting issues

If you find a wrong answer, a unclear explanation or a bug, please open an issue in this repository. Include the question or file concerned, what you expected, what happened instead, and — for factual corrections — a reliable source where possible.

## Licence

This project is released under the MIT Licence. See the `LICENSE` file for details.
