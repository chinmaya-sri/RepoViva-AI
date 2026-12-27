
def generate_practical_tasks(code_evidence, skill_evidence):

    tasks = []

    detected_skills = {
        item.get("skill")
        for item in skill_evidence
    }

    # Python programming task
    if "Python Programming" in detected_skills:
        tasks.append({
            "task_id": 1,
            "topic": "Python Programming",
            "title": "Create a Greeting Function",
            "description": "Write a Python function that accepts a name and returns a welcome message.",
            "expected_output": "A personalized welcome message",
            "difficulty": "Beginner"
        })

    # Object-oriented programming task
    if "Object-Oriented Programming" in detected_skills:
        tasks.append({
            "task_id": 2,
            "topic": "Object-Oriented Programming",
            "title": "Create a Python Class",
            "description": "Create a class with an attribute and a method that displays its value.",
            "expected_output": "A class containing an attribute and a method",
            "difficulty": "Intermediate"
        })

    # Mathematical computing task
    if "Mathematical Computing" in detected_skills:
        tasks.append({
            "task_id": 3,
            "topic": "Mathematical Computing",
            "title": "Calculate a Square Root",
            "description": "Use Python's math library to calculate the square root of a number.",
            "expected_output": "The calculated square root",
            "difficulty": "Beginner"
        })

    # Date and time task
    if "Date and Time Handling" in detected_skills:
        tasks.append({
            "task_id": 4,
            "topic": "Date and Time Handling",
            "title": "Display Current Date and Time",
            "description": "Use Python's datetime library to display the current date and time.",
            "expected_output": "Current date and time",
            "difficulty": "Beginner"
        })

    return {
        "total_tasks": len(tasks),
        "tasks": tasks,
        "assessment_type": "Rule-Based Practical Assessment",
        "execution_policy": "Tasks are generated from repository evidence. Uploaded code is not executed."
    }
