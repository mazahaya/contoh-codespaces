"""Contoh project Python sederhana untuk Codespaces / GitHub Actions."""
import sys
from datetime import datetime, timezone

def main():
    print("Halo dari project contoh!")
    print("Python:", sys.version)
    print("Waktu UTC:", datetime.now(timezone.utc).isoformat())
    print("Project berhasil dijalankan.")

if __name__ == "__main__":
    main()
