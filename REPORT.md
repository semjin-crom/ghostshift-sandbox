# GhostShift run c70bb6ddc4

## Request

Cross-check my draft against the official requirements below and build the checker.
OFFICIAL REQUIREMENTS (original text) — the submission form's required fields:
(required) Your name
(required) Email address
(required) What is your agent called?
(required) What does your agent do? A sentence or two is perfect.
(required) Which Sprites connector (or connectors) did you use?
(required) Link to your code (public github repo)
(required) Link to your demo (tell your agent to make the url public)
(required) Link to your post on X, Bluesky, LinkedIn, or Reddit (the one where you tagged @flydotio)
MY DRAFT (label => state):
Your name => Semjin
Email address => filled
What is your agent called? => GhostShift
What does your agent do? A sentence or two is perfect. => filled
Which Sprites connector (or connectors) did you use? => Custom API (OpenRouter) and GitHub
Link to your code (public github repo) => https://github.com/semjin-crom/ghostshift
Link to your demo (tell your agent to make the url public) => https://ghostshift-b72vx.sprites.app
Link to your post on X, Bluesky, LinkedIn, or Reddit (the one where you tagged @flydotio) => MISSING (not posted yet)
SPEC: solution.py defines only find_missing(requirements_text, draft_text), using exactly these rules: a requirements line starting with "(required) " has label line[11:]; a draft line splits as key, _, state = line.partition(" => "); an element is missing if its label is not a draft key or its state starts with "MISSING". Never hardcode the field list. test_solution.py is a separate file whose first line is exactly: from solution import find_missing. It embeds both documents above verbatim, asserts find_missing returns exactly the one genuinely missing element, asserts an empty list for the same draft with a post URL in place of the MISSING state, and prints the missing list and PASS. The report lists the missing element and the covered ones.

## Past failure matched

- Failure: I started building from a summary of the submission requirements instead of the original text. I edited a video with slides embedded, and only learned afterwards that the slides could be attached separately through the form — the whole edit had to be scrapped and the video rebuilt as demo-only.
- Lesson: A summary of the requirements is not the requirements. The actual form often differs from what you assume — in this case there was not even a dedicated field for what I had planned to write.
- Decision changed: Before building anything, open the official requirements in the original and the actual submission form, and list every required element from the source.

## Investigation report

Checked the draft against the official requirements. Found that 'Link to your post on X, Bluesky, LinkedIn, or Reddit (the one where you tagged @flydotio)' is missing in the draft. All other required fields are present and correctly filled. This decision reaffirms the importance of adhering strictly to the original requirements to avoid repeating past mistakes.

## Test result

passed=True attempts=1

```
PASS

```
