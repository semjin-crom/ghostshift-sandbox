def find_missing(requirements_text, draft_text):
    requirements = [line[11:].strip() for line in requirements_text.split('\n') if line.startswith('(required)')]
    draft_lines = draft_text.strip().split('\n')
    draft = {line.split(' => ')[0].strip(): line.split(' => ')[1].strip() for line in draft_lines}
    missing = [label for label in requirements if label not in draft or draft[label].startswith('MISSING')]
    return missing
