from event import calculate_fee
def test_student_fee():
    assert calculate_fee("student", 2) == 400
def test_faculty_fee():
    assert calculate_fee("faculty", 2) == 1000
def test_industry_fee():
    assert calculate_fee("industry", 2) == 2000
def test_single_student():
    assert calculate_fee("student", 1) == 200
