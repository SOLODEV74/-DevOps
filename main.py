from pathlib import Path


counts = {}


choice = input("Введи путь к папке:")
f = Path(choice) 


for item in f.iterdir():
    file = item.name.split(".")[-1]
    if file in counts:
        counts[file] += 1
    else:
        counts[file] = 1
print(counts)

input("Для выхода нажми Enter.....")

    
















