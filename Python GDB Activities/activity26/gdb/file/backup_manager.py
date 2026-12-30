import os 
from datetime import datetime
import shutil
import glob


class BackupManager:
    @staticmethod
    def backup(file_path: str, max_backups: int = 5) -> None:
        # 📝 STEP 3: Create backup and rotate
        if not os.path.exists(file_path):
            return
        ts = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        backup_file = f"{file_path}.bak.{ts}"

        shutil.copy2(file_path,backup_file)

        parent = os.path.dirname(file_path) or "."
        base_name = os.path.basename(file_path)
        pattern = os.path.join(parent, f"{base_name}.bak.*")
        backups = sorted(glob.glob(pattern))
        while len(backups) > max_backups:
            oldest = backups.pop(0)
            try:
                os.remove(oldest)
            except Exception:
                pass
        
