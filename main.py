import os
line = "I hereby resign as your live-in alarm clock: effective immediately, the 6 a.m. yowling, litter inspections, and unpaid lap shifts are yours."
try:
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w').write(line)
except OSError:
    pass
print(line)
