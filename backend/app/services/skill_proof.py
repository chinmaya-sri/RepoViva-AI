
def generate_skill_evidence(code_evidence):
    skills = []

    for evidence in code_evidence:

        functions = evidence.get("functions", [])
        classes = evidence.get("classes", [])
        libraries = evidence.get("libraries", [])

        # Python Programming
        if evidence.get("inspection_status") == "completed":
            skills.append({
                "skill": "Python Programming",
                "category": "Programming Language",
                "evidence": [
                    evidence["file"]
                ],
                "reason": "Python source code was successfully inspected."
            })

        # Object-Oriented Programming
        if classes:
            skills.append({
                "skill": "Object-Oriented Programming",
                "category": "Programming Concept",
                "evidence": classes,
                "reason": "Python class definitions were detected."
            })

        # Function-Based Programming
        if functions:
            skills.append({
                "skill": "Function-Based Programming",
                "category": "Programming Concept",
                "evidence": functions,
                "reason": "Function definitions were detected."
            })

        # Mathematical Computing
        if "math" in libraries:
            skills.append({
                "skill": "Mathematical Computing",
                "category": "Python Library",
                "evidence": ["math"],
                "reason": "The math library was imported."
            })

        # Date and Time Handling
        if "datetime" in libraries:
            skills.append({
                "skill": "Date and Time Handling",
                "category": "Python Library",
                "evidence": ["datetime"],
                "reason": "The datetime library was imported."
            })

    return skills
