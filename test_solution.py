def test_check_submission():
    from solution import check_submission
    requirements = ["Project Description", "Video Demo", "Source Code", "Readme File"]
    submission = ["Project Description", "Video Demo"]
    expected_missing = ["Source Code", "Readme File"]
    assert check_submission(requirements, submission) == expected_missing
    submission_complete = ["Project Description", "Video Demo", "Source Code", "Readme File"]
    assert check_submission(requirements, submission_complete) == []
    print('PASS')

test_check_submission()