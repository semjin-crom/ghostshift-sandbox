def find_missing(requirements_text, draft_text):
    requirements = [line[11:].strip() for line in requirements_text.split('\n') if line.startswith('(required)')]
    draft = {line.partition(' => ')[0].strip(): line.partition(' => ')[2].strip() for line in draft_text.split('\n')}
    missing = []
    for req in requirements:
        if req not in draft or draft[req].startswith('MISSING'):
            missing.append(req)
    return missing
