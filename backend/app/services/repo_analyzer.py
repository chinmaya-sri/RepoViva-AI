
import ast
import io
import zipfile
from collections import Counter

LANGUAGES = {
    ".py": "Python",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".java": "Java",
    ".html": "HTML",
    ".css": "CSS",
    ".cpp": "C++",
    ".c": "C",
    ".sql": "SQL"
}

SKIP_PARTS = {
    "node_modules",
    ".git",
    "__pycache__",
    "venv",
    ".venv"
}


def inspect_python_code(source_code):
    try:
        tree = ast.parse(source_code)

        functions = []
        classes = []
        libraries = []

        for node in ast.walk(tree):

            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                functions.append(node.name)

            elif isinstance(node, ast.ClassDef):
                classes.append(node.name)

            elif isinstance(node, ast.Import):
                for name in node.names:
                    libraries.append(name.name)

            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    libraries.append(node.module)

        return {
            "functions": sorted(set(functions)),
            "classes": sorted(set(classes)),
            "libraries": sorted(set(libraries)),
            "inspection_status": "completed"
        }

    except SyntaxError:
        return {
            "functions": [],
            "classes": [],
            "libraries": [],
            "inspection_status": "syntax_error"
        }


def analyze_repository(zip_content):

    try:
        archive = zipfile.ZipFile(io.BytesIO(zip_content))
    except zipfile.BadZipFile:
        raise ValueError("The uploaded file is not a valid ZIP archive.")

    language_count = Counter()
    project_files = []
    code_evidence = []
    total_size = 0

    for item in archive.infolist():

        if item.is_dir():
            continue

        parts = item.filename.replace("\\", "/").split("/")

        if any(part in SKIP_PARTS for part in parts):
            continue

        if item.file_size > 2 * 1024 * 1024:
            continue

        total_size += item.file_size

        if total_size > 30 * 1024 * 1024:
            raise ValueError("Uncompressed project size exceeds 30 MB.")

        filename = parts[-1]

        if "." not in filename:
            continue

        extension = "." + filename.rsplit(".", 1)[-1].lower()
        language = LANGUAGES.get(extension)

        if not language:
            continue

        language_count[language] += 1
        project_files.append(item.filename)

        if extension == ".py":
            try:
                source_code = archive.read(item).decode("utf-8")
                evidence = inspect_python_code(source_code)

                code_evidence.append({
                    "file": item.filename,
                    **evidence
                })

            except (UnicodeDecodeError, RuntimeError):
                code_evidence.append({
                    "file": item.filename,
                    "functions": [],
                    "classes": [],
                    "libraries": [],
                    "inspection_status": "could_not_read"
                })

        if len(project_files) >= 500:
            break

    if not project_files:
        raise ValueError("No supported source files were found.")

    return {
        "project_name": "Uploaded Project",
        "total_source_files": len(project_files),
        "languages_detected": dict(language_count),
        "source_files": project_files,
        "code_evidence": code_evidence,
        "analysis_status": "completed"
    }
