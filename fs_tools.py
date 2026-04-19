import os
from datetime import datetime
from PyPDF2 import PdfReader
from docx import Document


def read_file(filepath: str) -> dict:
    """
    Reads TXT, PDF, DOCX files and returns extracted content with metadata.
    """
    try:
        if not os.path.exists(filepath):
            return {"success": False, "error": "File not found"}

        ext = filepath.split('.')[-1].lower()
        content = ""

        if ext == "txt":
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()

        elif ext == "pdf":
            reader = PdfReader(filepath)
            for page in reader.pages:
                content += page.extract_text() or ""

        elif ext == "docx":
            doc = Document(filepath)
            content = "\n".join([p.text for p in doc.paragraphs])

        else:
            return {"success": False, "error": "Unsupported format"}

        metadata = {
            "filename": os.path.basename(filepath),
            "size": os.path.getsize(filepath),
            "modified": str(datetime.fromtimestamp(os.path.getmtime(filepath)))
        }

        return {
            "success": True,
            "content": content,
            "metadata": metadata
        }

    except Exception as e:
        return {"success": False, "error": str(e)}


def list_files(directory: str, extension: str = None) -> dict:
    """
    Lists files in a directory with optional extension filtering.
    ALWAYS returns a dictionary (important for Gemini).
    """
    try:
        if not os.path.exists(directory):
            return {"success": False, "error": "Directory not found"}

        files = []
        for file in os.listdir(directory):
            path = os.path.join(directory, file)

            if os.path.isfile(path):
                if extension and not file.lower().endswith(extension.lower()):
                    continue

                files.append({
                    "name": file,
                    "size": os.path.getsize(path),
                    "modified": str(datetime.fromtimestamp(os.path.getmtime(path)))
                })

        return {
            "success": True,
            "count": len(files),
            "files": files
        }

    except Exception as e:
        return {"success": False, "error": str(e)}


def write_file(filepath: str, content: str) -> dict:
    """
    Writes content to a file. Creates directories if needed.
    """
    try:
        # Handle case where filepath has no directory
        dir_name = os.path.dirname(filepath)
        if dir_name:
            os.makedirs(dir_name, exist_ok=True)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

        return {
            "success": True,
            "message": "File written successfully",
            "path": filepath
        }

    except Exception as e:
        return {"success": False, "error": str(e)}


def search_in_file(filepath: str, keyword: str) -> dict:
    """
    Searches for keyword in file and returns matches with context.
    Case-insensitive search.
    """
    try:
        result = read_file(filepath)
        if not result["success"]:
            return result

        content = result["content"]
        content_lower = content.lower()
        keyword_lower = keyword.lower()

        matches = []
        idx = content_lower.find(keyword_lower)

        while idx != -1:
            start = max(0, idx - 40)
            end = min(len(content), idx + 40)

            matches.append(content[start:end])
            idx = content_lower.find(keyword_lower, idx + 1)

        return {
            "success": True,
            "keyword": keyword,
            "count": len(matches),
            "matches": matches
        }

    except Exception as e:
        return {"success": False, "error": str(e)}