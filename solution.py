def check_submission(requirements, submission):
    missing_elements = [req for req in requirements if req not in submission]
    return missing_elements

def main():
    requirements = ["Project Description", "Video Demo", "Source Code", "Readme File"]
    submission = ["Project Description", "Video Demo"]  # Example submission
    missing = check_submission(requirements, submission)
    if missing:
        print('Missing elements:', missing)
    else:
        print('All required elements are present.')

if __name__ == '__main__':
    main()