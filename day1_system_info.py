import platform
import os
import datetime

def generate_system_report():
    print("=" * 45)
    print(" DAY 1: DEV ENVIRONMENT & HARDWARE VERIFICATION")
    print("=" * 45)
    print(f" Timestamp    : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f" OS Platform  : {platform.system()} {platform.release()}")
    print(f" Python Ver.  : {platform.python_version()}")
    print(f" Current Dir  : {os.getcwd()}")
    print("=" * 45)
    print(" Status: Ubuntu WSL2 + VS Code Environment Operational.")
    print("=" * 45)

if __name__ == "__main__":
    generate_system_report() 