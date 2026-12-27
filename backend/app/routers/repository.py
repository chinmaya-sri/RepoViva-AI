
import io
import re
import zipfile

import requests

from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel

from app.services.repo_analyzer import analyze_repository
from app.services.skill_proof import generate_skill_evidence
from app.services.repo_viva import generate_viva_questions
from app.services.practical_assessment import generate_practical_tasks


router = APIRouter(prefix="/repository", tags=["Repository"])


class GitHubRequest(BaseModel):
    repository_url: str


def generate_analysis_result(content):
    result = analyze_repository(content)

    code_evidence = result.get("code_evidence", [])

    skill_evidence = generate_skill_evidence(code_evidence)

    viva_result = generate_viva_questions(
        code_evidence,
        skill_evidence
    )

    practical_result = generate_practical_tasks(
        code_evidence,
        skill_evidence
    )

    result["skill_evidence"] = skill_evidence
    result["viva_assessment"] = viva_result
    result["practical_assessment"] = practical_result

    return result


@router.post("/analyze")
async def analyze_project(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".zip"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a ZIP file."
        )

    content = await file.read()

    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="ZIP file must be smaller than 10 MB."
        )

    try:
        return generate_analysis_result(content)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


@router.post("/analyze-github")
def analyze_github_repository(request: GitHubRequest):

    repository_url = request.repository_url.strip()

    pattern = r"^https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?/?$"

    match = re.fullmatch(pattern, repository_url)

    if not match:
        raise HTTPException(
            status_code=400,
            detail="Please provide a valid public GitHub repository URL."
        )

    owner = match.group(1)
    repository = match.group(2)

    if owner in {".", ".."} or repository in {".", ".."}:
        raise HTTPException(
            status_code=400,
            detail="Invalid GitHub repository URL."
        )

    api_url = f"https://api.github.com/repos/{owner}/{repository}"

    try:
        repo_response = requests.get(
            api_url,
            headers={"Accept": "application/vnd.github+json"},
            timeout=15
        )

        if repo_response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="Repository not found or not publicly accessible."
            )

        repo_response.raise_for_status()

        repo_data = repo_response.json()
        default_branch = repo_data.get("default_branch")

        if not default_branch:
            raise HTTPException(
                status_code=400,
                detail="Could not identify the repository's default branch."
            )

        archive_url = (
            f"https://codeload.github.com/"
            f"{owner}/{repository}/zip/refs/heads/{default_branch}"
        )

        archive_response = requests.get(
            archive_url,
            timeout=30
        )

        archive_response.raise_for_status()

        content = archive_response.content

        if len(content) > 10 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="GitHub repository ZIP must be smaller than 10 MB."
            )

        if not zipfile.is_zipfile(io.BytesIO(content)):
            raise HTTPException(
                status_code=400,
                detail="Could not download a valid repository ZIP archive."
            )

        result = generate_analysis_result(content)

        result["repository_source"] = "GitHub"
        result["repository_url"] = repository_url

        return result

    except HTTPException:
        raise

    except requests.RequestException:
        raise HTTPException(
            status_code=502,
            detail="Unable to access the GitHub repository. Please try again."
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

