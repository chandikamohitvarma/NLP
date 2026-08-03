def check_agreement(subject, verb):
    singular = ["he", "she", "it", "boy", "girl"]
    plural = ["they", "we", "boys", "girls"]

    if subject.lower() in singular and verb.endswith("s"):
        return "Agreement Correct"

    elif subject.lower() in plural and not verb.endswith("s"):
        return "Agreement Correct"

    else:
        return "Agreement Incorrect"

print(check_agreement("He", "runs"))
print(check_agreement("They", "run"))
print(check_agreement("He", "run"))
