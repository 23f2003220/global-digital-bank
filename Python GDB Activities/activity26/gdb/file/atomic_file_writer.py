import os
from typing import List

class AtomicFileWriter:
    @staticmethod
    def write(file_path: str, lines: List[str]) -> None:
        # 📝 STEP 1: Write to temp and atomic replace
        parent = os.path.dirname(file_path)

        if parent:
            os.makedirs(parent,exist_ok=True)

        temp_path = file_path + ".tmp"

        with open(temp_path, "w", encoding="utf-8") as f:
            for line in lines:
                f.write(line+"\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(temp_path, file_path)
