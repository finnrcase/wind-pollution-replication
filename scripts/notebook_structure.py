"""Minimal question notebook templates using the supplied assignment transcription."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
ASSIGNMENT = json.loads((ROOT / 'references/assignment_questions.json').read_text(encoding='utf-8'))
SETUP = '00_setup_and_sources.ipynb'
STATUSES = ('Not started', 'In progress', 'Ready for review', 'Changes requested', 'Complete')
QUESTIONS = {
    1: dict(filename='01_question1_original_study_summary.ipynb'),
    2: dict(filename='02_question2_data_acquisition_and_description.ipynb'),
    3: dict(filename='03_question3_replication_analysis.ipynb'),
    4: dict(filename='04_question4_critical_evaluation_and_robustness.ipynb'),
    5: dict(filename='05_question5_conclusion_and_reflection.ipynb'),
}
for number, spec in QUESTIONS.items():
    spec.update(ASSIGNMENT['questions'][str(number)])
EXPECTED_NOTEBOOKS = (SETUP, *(spec['filename'] for spec in QUESTIONS.values()))


def question_header(number):
    spec = QUESTIONS[number]
    return f'''# Question {number}: {spec['title']}

Question number and title: {number} — {spec['title']}

Owner: Unassigned

Assigned reviewer: Unassigned

Reviewed by: —

Review date: —

Status: Not started'''


def assignment_instructions(number):
    spec = QUESTIONS[number]
    blocks = ['## Question to answer', f"**{number}. {spec['title']} ({spec['points']} points)**"]
    for part in spec['parts']:
        statement = f"**({part['letter']}) {part['label']}:**"
        if part['instruction']:
            statement += ' ' + part['instruction']
        if part['bullets']:
            statement += '\n\n' + '\n'.join('- ' + bullet for bullet in part['bullets'])
        blocks.append(statement)
    if number == 4:
        rubric = ASSIGNMENT['separate_rubric']
        blocks.extend(['---', f"## {rubric['title']} — {rubric['points']} points",
                       'Separate assessment rubric category.', rubric['criteria']])
    return '\n\n'.join(blocks)


def scaffold_cells(number, nbf):
    return [nbf.v4.new_markdown_cell(question_header(number)),
            nbf.v4.new_markdown_cell(assignment_instructions(number))]
