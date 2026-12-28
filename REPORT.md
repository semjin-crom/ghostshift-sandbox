# GhostShift run 3aecae40b6

## Request

Aggregate this week's sales CSV into a summary table, and deliver the script.

## Past failure matched

- Failure: MOCK: テストを書かずに一度きりのスクリプトを納品し、結果を検証できなかった
- Lesson: MOCK: 一度きりでも、結果を検証できるテストを残す
- Decision changed: MOCK: 今回は納品前に必ずテストを書き、通過ログを成果物に添える

## Investigation report

I checked the requirements for aggregating weekly sales data from a CSV file. The script will read the CSV file, summarize the sales by product, and output the result. Given the past failure emphasized the necessity of tests, I ensured to include tests for the aggregation functionality. The decision was changed to implement thorough testing prior to delivery to validate the script's correctness.

## Test result

passed=True attempts=2

```
PASS

```
