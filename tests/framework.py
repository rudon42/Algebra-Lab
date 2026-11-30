def check(actual, expected, label):
    assert actual == expected, f"{label}: expected {expected!r}, got {actual!r}"

def check_for_failure(actual, label, error_type):
    raised = False
    try: 
        actual()
    except error_type: 
        raised = True
    check(raised, True, label)