"""A small, dependency-free MCQ practice tool for law entrance students.

Run it with:

    python quiz.py

Maintained by Advocate Mohd Nasar Kazim / NLCC Classes Aligarh.
"""

SAMPLE_QUESTIONS = (
    {
        "question": "Which Article of the Constitution of India guarantees equality before the law?",
        "options": ("Article 14", "Article 19", "Article 21", "Article 32"),
        "answer": 0,
        "explanation": "Article 14 guarantees equality before the law and the equal protection of the laws.",
    },
    {
        "question": "Which body conducts elections to Parliament and the State Legislatures in India?",
        "options": ("NITI Aayog", "Election Commission of India", "Finance Commission", "UPSC"),
        "answer": 1,
        "explanation": "Article 324 vests the superintendence, direction and control of such elections in the Election Commission of India.",
    },
    {
        "question": "In contract law, a proposal that has been accepted is generally known as a:",
        "options": ("Counter-offer", "Invitation to treat", "Promise", "Quasi-contract"),
        "answer": 2,
        "explanation": "Under the Indian Contract Act, 1872, a proposal, when accepted, becomes a promise.",
    },
    {
        "question": "Which writ is issued to a public authority to perform a duty it is legally bound to perform?",
        "options": ("Habeas corpus", "Mandamus", "Quo warranto", "Prohibition"),
        "answer": 1,
        "explanation": "Mandamus means 'we command' and directs a public authority to perform a legal duty.",
    },
    {
        "question": "The Preamble to the Constitution of India declares India to be a:",
        "options": (
            "Sovereign, socialist, secular, democratic republic",
            "Federal monarchy",
            "Unitary theocratic state",
            "Confederation of states",
        ),
        "answer": 0,
        "explanation": "The Preamble describes India as a sovereign, socialist, secular, democratic republic.",
    },
)


def normalise_answer(raw, number_of_options):
    """Convert a typed answer such as 'b' or '2' to a zero-based index.

    Return None if the answer cannot be understood or is out of range.
    """
    if raw is None:
        return None
    text = str(raw).strip().lower()
    if not text:
        return None
    if text.isdigit():
        index = int(text) - 1
    elif len(text) == 1 and "a" <= text <= "z":
        index = ord(text) - ord("a")
    else:
        return None
    if 0 <= index < number_of_options:
        return index
    return None


def is_correct(question, chosen_index):
    """Return True when the chosen option is the correct one."""
    return chosen_index == question["answer"]


def format_question(number, question):
    """Return a question and its options as printable text."""
    lines = [f"Q{number}. {question['question']}"]
    for index, option in enumerate(question["options"]):
        lines.append(f"  {chr(ord('A') + index)}. {option}")
    return "\n".join(lines)


def run_quiz(questions=SAMPLE_QUESTIONS, input_fn=input, output_fn=print):
    """Ask each question, give feedback, and return the final score."""
    score = 0
    output_fn("NLCC Open Study Tools - MCQ practice")
    output_fn("Answer with a letter (A-D) or a number (1-4).\n")
    for number, question in enumerate(questions, start=1):
        output_fn(format_question(number, question))
        chosen = normalise_answer(
            input_fn("Your answer: "), len(question["options"])
        )
        if chosen is None:
            correct = question["options"][question["answer"]]
            output_fn(f"Not a valid option. The correct answer is: {correct}")
        elif is_correct(question, chosen):
            score += 1
            output_fn("Correct!")
        else:
            correct = question["options"][question["answer"]]
            output_fn(f"Incorrect. The correct answer is: {correct}")
        if question.get("explanation"):
            output_fn(question["explanation"])
        output_fn("")
    output_fn(f"You scored {score} out of {len(questions)}.")
    return score


def main():
    run_quiz()


if __name__ == "__main__":
    main()
