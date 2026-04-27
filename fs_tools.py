import os
from datetime import datetime


def list_files(directory, extension=None):
    files_data = []

    try:
        for file_name in os.listdir(directory):
            full_path = os.path.join(directory, file_name)

            if os.path.isfile(full_path):
                if extension and not file_name.endswith(extension):
                    continue

                file_info = {
                    "name": file_name,
                    "size": os.path.getsize(full_path),
                    "modified": datetime.fromtimestamp(
                        os.path.getmtime(full_path)
                    ).strftime("%Y-%m-%d %H:%M:%S")
                }

                files_data.append(file_info)

        return files_data

    except Exception as e:
        return {"error": str(e)}


def read_file(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            content = file.read()

        return {
            "success": True,
            "filepath": filepath,
            "content": content,
            "characters": len(content)
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
    
def search_in_file(filepath, keyword):
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            content = file.read()

        lower_content = content.lower()
        lower_keyword = keyword.lower()

        if lower_keyword in lower_content:
            return {
                "success": True,
                "found": True,
                "filepath": filepath,
                "keyword": keyword
            }

        return {
            "success": True,
            "found": False,
            "filepath": filepath,
            "keyword": keyword
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
    
def write_file(filepath, content):
    try:
        with open(filepath, "w", encoding="utf-8") as file:
            file.write(content)

        return {
            "success": True,
            "filepath": filepath,
            "message": "File written successfully"
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }