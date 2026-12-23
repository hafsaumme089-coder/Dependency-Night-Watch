from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel
from scanner import (
    scan_dependency,
    parse_requirements,
    parse_package_json
)
from ai_service import analyze_dependencies
from io import BytesIO
from zipfile import ZipFile, BadZipFile
import json


app = FastAPI(
    title="Dependency Night Watch",
    description="Dependency Vulnerability Scanner with Local AI",
    version="1.0.0"
)
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ScanRequest(BaseModel):
    package_name: str
    version: str
    ecosystem: str = "PyPI"


def scan_list(dependencies):
    results = []

    for dep in dependencies:
        vulnerabilities = scan_dependency(
            dep["name"],
            dep["version"],
            dep["ecosystem"]
        )

        if isinstance(vulnerabilities, dict):
            raise HTTPException(
                status_code=502,
                detail=f"Scanning failed for {dep['name']}"
            )

        results.append({
            **dep,
            "vulnerabilities_found": len(vulnerabilities),
            "vulnerabilities": vulnerabilities
        })

    return results


@app.get("/")
def home():
    return {
        "message": "Welcome to Dependency Night Watch!",
        "status": "Running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/scan")
def scan(request: ScanRequest):
    result = scan_dependency(
        request.package_name,
        request.version,
        request.ecosystem
    )

    if isinstance(result, dict) and "error" in result:
        raise HTTPException(
            status_code=502,
            detail=result["error"]
        )

    return {
        "package": request.package_name,
        "version": request.version,
        "vulnerabilities_found": len(result),
        "vulnerabilities": result
    }


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    filename = (file.filename or "").lower()

    content = await file.read(10 * 1024 * 1024 + 1)

    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="Maximum upload size is 10 MB."
        )

    dependencies = []

    try:
        if filename.endswith(".txt"):
            dependencies = parse_requirements(
                content.decode("utf-8")
            )

        elif filename.endswith(".json"):
            dependencies = parse_package_json(
                content.decode("utf-8")
            )

        elif filename.endswith(".zip"):
            with ZipFile(BytesIO(content)) as archive:

                files = [
                    item for item in archive.infolist()
                    if not item.is_dir()
                ]

                if len(files) > 100:
                    raise HTTPException(
                        status_code=400,
                        detail="ZIP contains too many files."
                    )

                total_size = sum(
                    item.file_size for item in files
                )

                if total_size > 20 * 1024 * 1024:
                    raise HTTPException(
                        status_code=400,
                        detail="ZIP contents exceed 20 MB."
                    )

                for item in files:
                    name = item.filename.split("/")[-1].lower()

                    if name not in [
                        "requirements.txt",
                        "package.json"
                    ]:
                        continue

                    text = archive.read(item).decode("utf-8")

                    if name == "requirements.txt":
                        dependencies.extend(
                            parse_requirements(text)
                        )
                    else:
                        dependencies.extend(
                            parse_package_json(text)
                        )

        else:
            raise HTTPException(
                status_code=400,
                detail="Upload .txt, .json or .zip files only."
            )

    except HTTPException:
        raise

    except (
        UnicodeDecodeError,
        json.JSONDecodeError,
        BadZipFile,
        OSError
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted dependency file."
        )

    # Scan dependencies for known vulnerabilities
    results = scan_list(dependencies)

    # Generate AI security analysis using local Qwen
    ai_analysis = analyze_dependencies({
        "dependencies_scanned": len(results),
        "results": results
    })

    return {
        "filename": filename,
        "dependencies_scanned": len(results),
        "results": results,
        "ai_analysis": ai_analysis
    }