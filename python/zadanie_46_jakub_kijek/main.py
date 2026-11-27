# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.15

from datetime import datetime

now = datetime.now()

print(f"current time: {now:%H:%M:%S}")
