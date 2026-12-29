import random


QUESTIONS = [
    (
        'Which component executes general instructions?',
        'CPU',
        (
            'SSD',
            'Monitor',
        ),
    ),
    (
        'Which memory usually loses its contents without power?',
        'RAM',
        (
            'SSD',
            'Flash drive',
        ),
    ),
    (
        'How many bits make one byte?',
        '8',
        (
            '4',
            '16',
        ),
    ),
    (
        'Which software manages hardware resources?',
        'Operating system',
        (
            'Text file',
            'Spreadsheet',
        ),
    ),
    (
        "What identifies a file's location?",
        'Path',
        (
            'Font',
            'Screen resolution',
        ),
    ),
    (
        'What does Get-Location display?',
        'Current directory',
        (
            'CPU temperature',
            'Free RAM',
        ),
    ),
    (
        'What connects devices so they can exchange data?',
        'Network',
        (
            'Compiler',
            'Keyboard',
        ),
    ),
    (
        'Where does cloud storage typically keep files?',
        'Remote servers',
        (
            'Only local RAM',
            'Clipboard',
        ),
    ),
    (
        'What helps protect accounts if one password leaks?',
        'Unique passwords',
        (
            'One shared password',
            'Public password hints',
        ),
    ),
    (
        'How should you check an unexpected sign-in alert?',
        'Open the official app directly',
        (
            'Reply with your password',
            'Follow the message link',
        ),
    ),
    (
        'What is malware?',
        'Harmful software',
        (
            'A backup',
            'A display setting',
        ),
    ),
    (
        'What does HTTPS protect?',
        'Data in transit',
        (
            'All local files',
            'Every website visitor from fraud',
        ),
    ),
    (
        'What does the 3-2-1 backup rule recommend?',
        'Three copies on two media with one offsite',
        (
            'Three files on one drive',
            'One copy only',
        ),
    ),
    (
        'Why install security updates?',
        'Fix known vulnerabilities',
        (
            'Disable backups',
            'Remove passwords',
        ),
    ),
    (
        'What adds another check beyond a password?',
        'MFA',
        (
            'A username',
            'A browser bookmark',
        ),
    ),
]


def ask_question(number, question):
    prompt, correct, alternatives = question
    choices = [correct, *alternatives]
    random.shuffle(choices)

    print(f"{number}. {prompt}")
    options = dict(zip("ABC", choices))
    for letter, choice in options.items():
        print(f"  {letter}. {choice}")

    answer = input("Choose A, B or C: ").strip().upper()
    while answer not in options:
        answer = input("Please enter A, B or C: ").strip().upper()

    return options[answer] == correct


def print_summary(results):
    print("=== Baseline Summary ===")
    print(f"Total: {sum(results)}/{len(results)}")
    print(f"Computing Fundamentals: {sum(results[:8])}/8")
    print(f"Digital Safety: {sum(results[8:])}/7")

    for number, correct in enumerate(results, 1):
        print(f"Q{number:02}", "Correct" if correct else "Review")


def run_quiz():
    results = []
    for number, question in enumerate(QUESTIONS, 1):
        correct = ask_question(number, question)
        results.append(correct)

    print_summary(results)
    return results


if __name__ == "__main__":
    results = run_quiz()
