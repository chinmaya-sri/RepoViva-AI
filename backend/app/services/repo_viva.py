
def generate_viva_questions(code_evidence, skill_evidence):

    questions = []

    for item in code_evidence:

        functions = item.get("functions", [])
        classes = item.get("classes", [])
        libraries = item.get("libraries", [])

        # Questions about functions
        for function in functions:
            questions.append({
                "topic": "Python Functions",
                "question": f"What is the purpose of the {function}() function in your project?",
                "evidence": function
            })

        # Questions about classes
        for class_name in classes:
            questions.append({
                "topic": "Object-Oriented Programming",
                "question": f"Why did you create the {class_name} class in your project?",
                "evidence": class_name
            })

        # Questions about libraries
        for library in libraries:
            questions.append({
                "topic": "Python Libraries",
                "question": f"Why did you import the {library} library in your project?",
                "evidence": library
            })

    return {
        "total_questions": len(questions),
        "questions": questions,
        "assessment_type": "Rule-Based Technical Viva"
    }
