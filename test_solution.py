from solution import find_missing

def test_find_missing():
    requirements_text = """
(required) Your name
(required) Email address
(required) What is your agent called?
(required) What does your agent do? A sentence or two is perfect.
(required) Which Sprites connector (or connectors) did you use?
(required) Link to your code (public github repo)
(required) Link to your demo (tell your agent to make the url public)
(required) Link to your post on X, Bluesky, LinkedIn, or Reddit (the one where you tagged @flydotio)
"""
    draft_text_missing = """
Your name => Semjin
Email address => filled
What is your agent called? => GhostShift
What does your agent do? A sentence or two is perfect. => filled
Which Sprites connector (or connectors) did you use? => Custom API (OpenRouter) and GitHub
Link to your code (public github repo) => https://github.com/semjin-crom/ghostshift
Link to your demo (tell your agent to make the url public) => https://ghostshift-b72vx.sprites.app
Link to your post on X, Bluesky, LinkedIn, or Reddit (the one where you tagged @flydotio) => MISSING
"""
    expected_missing = ["Link to your post on X, Bluesky, LinkedIn, or Reddit (the one where you tagged @flydotio)"]
    assert find_missing(requirements_text, draft_text_missing) == expected_missing

    draft_text_filled = """
Your name => Semjin
Email address => filled
What is your agent called? => GhostShift
What does your agent do? A sentence or two is perfect. => filled
Which Sprites connector (or connectors) did you use? => Custom API (OpenRouter) and GitHub
Link to your code (public github repo) => https://github.com/semjin-crom/ghostshift
Link to your demo (tell your agent to make the url public) => https://ghostshift-b72vx.sprites.app
Link to your post on X, Bluesky, LinkedIn, or Reddit (the one where you tagged @flydotio) => https://twitter.com/example
"""
    assert find_missing(requirements_text, draft_text_filled) == []

    print("Missing elements:", find_missing(requirements_text, draft_text_missing))
    print("PASS")

test_find_missing()