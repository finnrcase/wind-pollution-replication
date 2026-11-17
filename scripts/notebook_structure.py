"""Notebook names and editable organizational scaffolds; no analysis is generated."""
import string

SETUP = '00_setup_and_sources.ipynb'
STATUSES = ('Not started', 'In progress', 'Ready for review', 'Changes requested', 'Complete')
QUESTIONS = {
    1: dict(filename='01_question1_original_study_summary.ipynb', title='Original Study Summary',
            points=15, subparts=6, owner='Questions 1 and 5 owner', reviewer='Question 4 owner',
            inputs='Original paper with version and page references; source log in ../references/SOURCES.md.',
            outputs='Cited study summary in our own wording, covering all verified Question 1 subparts.'),
    2: dict(filename='02_question2_data_acquisition_and_description.ipynb', title='Data Acquisition and Description',
            points=20, subparts=5, owner='Question 2 owner', reviewer='Questions 1 and 5 owner',
            inputs='Official dataset, original Stata code and README; source log; paper summary statistics.',
            outputs='Provenance, variable dictionary, missingness/time audit, sample flow, transformation log, and descriptive comparisons.'),
    3: dict(filename='03_question3_replication_analysis.ipynb', title='Replication Analysis',
            points=30, subparts=5, owner='Question 3 owner', reviewer='Question 2 owner',
            inputs='Question 2 documented data and sample; original code/README; version-labelled Table 3 and Figure 1 benchmarks.',
            outputs='Six Table 3 models, original-versus-replicated comparison, Figure 1, and discrepancy investigation.'),
    4: dict(filename='04_question4_critical_evaluation_and_robustness.ipynb', title='Critical Evaluation and Robustness',
            points=25, subparts=3, owner='Question 4 owner', reviewer='Question 3 owner',
            inputs='Question 3 baseline results and saved artifacts; original paper; documented sample and shared estimation functions.',
            outputs='Evidence-backed critique and policy discussion; separately identified Diagnostics & Robustness results (20 additional rubric points).'),
    5: dict(filename='05_question5_conclusion_and_reflection.ipynb', title='Conclusion and Reflection',
            points=10, subparts=4, owner='Questions 1 and 5 owner', reviewer='Question 4 owner',
            inputs='Reviewed findings from Questions 1–4; limitations, reproducibility record, and actual team contributions.',
            outputs='Supported conclusion and reflection; no new or invented findings.'),
}
EXPECTED_NOTEBOOKS = (SETUP, *(spec['filename'] for spec in QUESTIONS.values()))


def question_header(number):
    spec = QUESTIONS[number]
    return f'''# Question {number}: {spec['title']}

Question number and title: {number} — {spec['title']}

Owner: Unassigned

Assigned reviewer: Unassigned

Reviewed by: —

Review date: —

Status: Not started

**Editable team record.** Status options: {'; '.join(STATUSES)}.
Ownership role: {spec['owner']}. Review responsibility: {spec['reviewer']}.
Questions 1 and 5 have the same owner and remain separate notebooks. Names stay unassigned until the team chooses roles.
Restructuring does not complete this question. Only the actual reviewer records their name, date, and sign-off.
'''


def assignment_placeholder(number):
    spec = QUESTIONS[number]
    blocks = [f'''## Assignment instructions — exact wording pending

**MISSING INPUT: `Project2 (1) (1).pdf`.** The assignment PDF is absent from this checkout.
The quoted blocks below are placeholders, not reconstructed assignment wording.
Subpart labels are provisional, taken from PLAN.md; verify the count, lettering, full instructions, and points against the actual PDF.
Replace each placeholder with a word-for-word transcription, preserving numbering and lettering.

> {number}. [EXACT QUESTION TITLE AND INTRODUCTORY INSTRUCTIONS PENDING ASSIGNMENT PDF]''']
    for letter in string.ascii_lowercase[:spec['subparts']]:
        blocks.append(f'> {number}({letter}). [EXACT SUBPART WORDING PENDING ASSIGNMENT PDF]')
    blocks.append('End of assignment-wording placeholders. Everything below is our project organization, not quoted assignment text.')
    return '\n\n'.join(blocks)


def question_brief(number):
    spec = QUESTIONS[number]
    extra = (' Diagnostics & Robustness is a separate 20-point rubric category below; '
             'it is not part of the original numbered Question 4 wording.') if number == 4 else ''
    return f'''## Points

{spec['points']} points — supplied by the user; PDF verification pending.{extra}
Numbered questions total 100 points; the separate Diagnostics & Robustness category adds 20, for 120 total.

## Inputs needed

{spec['inputs']}

## Outputs expected

{spec['outputs']}

## Completion checklist

- [ ] Exact assignment question, every subpart, and points verified against the PDF.
- [ ] All assigned subparts addressed in matching response sections.
- [ ] Sources, versions, and assumptions documented.
- [ ] Relevant code runs from a fresh kernel, with required inputs loaded independently; mark N/A with a reason for purely written work.
- [ ] Results and explanations agree; any blocked work is identified.
- [ ] Reviewer checks completed and comments resolved.
- [ ] Actual reviewer has recorded their name and review date above.

Written review checks accuracy and support from the paper and our results. Technical review also reruns the relevant code.
Keep shared loading, sample-selection, and estimation functions in `../scripts/`; do not copy them into multiple notebooks.
Each notebook must load its own inputs and must not depend on another notebook's live Python session.
Do not check off review items or mark Complete merely because this scaffold exists.
'''


def response_placeholders(number):
    return '\n\n'.join(
        f'### Response {number}({letter}) — provisional label\n\n'
        'TODO after checking the exact assignment wording. Add the response here, or link to a supporting section below without duplicating it.'
        for letter in string.ascii_lowercase[:QUESTIONS[number]['subparts']]
    )


def scaffold_cells(number, nbf):
    return [nbf.v4.new_markdown_cell(text) for text in
            (question_header(number), assignment_placeholder(number), question_brief(number),
             '## Responses\n\n' + response_placeholders(number))]
