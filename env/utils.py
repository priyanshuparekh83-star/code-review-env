import subprocess
import tempfile
import os

def run_tests_on_code(code: str, test_code: str) -> dict:
    """
    Executes the provided code and test_code dynamically via subprocess and captures results.
    Uses tempfile to write a safe, deterministic execution environment.
    """
    with tempfile.TemporaryDirectory() as temp_dir:
        file_path = os.path.join(temp_dir, "test_target.py")
        
        # Combine the target code and test code block into a single executable script
        full_code = f"{code}\n\n{test_code}"
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(full_code)
            
        try:
            result = subprocess.run(
                ["python", file_path],
                capture_output=True,
                text=True,
                timeout=5
            )
            return {
                "success": result.returncode == 0,
                "output": result.stdout.strip(),
                "error": result.stderr.strip(),
                "returncode": result.returncode
            }
        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "output": "",
                "error": "Execution timed out.",
                "returncode": -1
            }
        except Exception as e:
            return {
                "success": False,
                "output": "",
                "error": f"Execution error: {str(e)}",
                "returncode": -2
            }
