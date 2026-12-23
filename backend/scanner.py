import requests
import json
import re

OSV_API = "https://api.osv.dev/v1/query"


def scan_dependency(package_name, version, ecosystem):
    payload = {
        "package": {
            "name": package_name,
            "ecosystem": ecosystem
        },
        "version": version
    }

    try:
        response = requests.post(
            OSV_API,
            json=payload,
            timeout=20
        )
        response.raise_for_status()

        data = response.json()
        vulnerabilities = data.get("vulns", [])

        results = []

        for vuln in vulnerabilities:
            results.append({
                "id": vuln.get("id"),
                "summary": vuln.get(
                    "summary", "No description available"
                ),
                "severity": vuln.get(
                    "database_specific", {}
                ).get("severity", "UNKNOWN")
            })

        return results

    except requests.RequestException as error:
        return {"error": str(error)}


def parse_requirements(content):
    dependencies = []

    for line in content.splitlines():
        line = line.strip()

        if not line or line.startswith("#"):
            continue

        match = re.match(
            r"^([A-Za-z0-9_.-]+)==([^\s;]+)",
            line
        )

        if match:
            dependencies.append({
                "name": match.group(1),
                "version": match.group(2),
                "ecosystem": "PyPI"
            })

    return dependencies


def parse_package_json(content):
    data = json.loads(content)
    dependencies = []

    for section in ["dependencies", "devDependencies"]:
        packages = data.get(section, {})

        for name, version in packages.items():
            version = re.sub(r"^[\^~v=]+", "", version)

            if re.match(r"^\d+\.\d+", version):
                dependencies.append({
                    "name": name,
                    "version": version,
                    "ecosystem": "npm"
                })

    return dependencies