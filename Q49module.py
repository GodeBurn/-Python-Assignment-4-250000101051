def calculate_total(marks):
    return sum(marks)

def calculate_percentage(marks, max_per_subject=100):
    if not marks or max_per_subject <= 0:
        return 0.0
    return (sum(marks) / (len(marks) * max_per_subject)) * 100

def determine_grade(percentage):
    if percentage >= 90:
        return "A+"
    if percentage >= 75:
        return "A"
    if percentage >= 60:
        return "B"
    if percentage >= 40:
        return "C"
    return "F"
