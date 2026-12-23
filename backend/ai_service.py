import json
import urllib.request
import urllib.error

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5-coder:7b"


def analyze_dependencies(scan_results):
    """
    Uses local Qwen AI to explain dependency scan results.
    """

    prompt = f"""
You are a software security assistant for Dependency Night Watch.

Analyze the following dependency scan results:

{json.dumps(scan_results, indent=2, default=str)}

Provide:
1. Summary of security findings.
2. Explanation of identified vulnerabilities.
3. Risk and potential impact.
4. Recommended fixes.
5. Security best practices.

Do not invent vulnerabilities or package details.
If information is missing, clearly mention it.
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        data = json.dumps(payload).encode("utf-8")

        request = urllib.request.Request(
            OLLAMA_URL,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urllib.request.urlopen(request, timeout=600) as response:
            result = json.loads(response.read().decode("utf-8"))

        return {
            "success": True,
            "analysis": result.get("response", "")
        }

    except urllib.error.URLError as error:
        return {
            "success": False,
            "error": f"Ollama connection failed: {error}"
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error)
        }