from src.config.config import AdventConfig

advent = AdventConfig()

r = advent.get_input(day=1)

text = r.text.strip()

numList = text.split("\n")

newDict = {}

for i in numList:
    iCount = newDict[i] if i in newDict else 0
    newDict[i] = iCount+1

sortedDict = {key: val for key, val in sorted(newDict.items(), key=lambda item: item[1])}

sortedList = list(sortedDict)

print(f"3 most often multiplied {int(sortedList[-1]) * int(sortedList[-2]) * int(sortedList[-3])} ")


print(f"3 least often multiplied {int(sortedList[0]) * int(sortedList[1]) * int(sortedList[2])} ")





