from src.config.config import AdventConfig

advent = AdventConfig()

r = advent.get_input(day=2)

# this is the track 
waypoints = tuple("roygbv")
sortRef = tuple("rvbgyo")

def theTrade(text):
    distance = 0
    leftCount = 0
    prev = 0
    for n, i in enumerate(text): 
        #current count 
        count= waypoints.index(i)
        #logic - count being equal to the previous goes to the next one which is the lenght of the waypoints, count-prev to get the next steps without circlilng back since the count which is the current is greater than the prev. Lastly if it does circle back and prev is greater than count we keep track of the remaining steps from the previous track and append it to the next steps however long the count is (count + leftCount)
        leftCount= 6 if count == prev else (count - prev) if prev < count else (leftCount + count)
        wayLen = len(waypoints)
        distance += leftCount
        #previous remainging steps from previous track 
        leftCount = wayLen - count
        prev = count

    return distance 

textAns = r.text.strip()

# hehe fuck you bitch im using python mofo lol 
sortedText = sorted(textAns, key=lambda x: sortRef.index(x)) # lambda just gets the order for which it is index the letter is from the sorting refernce

#test_texts = {"vvvvvv": 35, "roygbv": 11, "vbgyorryrrvr": 54, "yybb": 16}

#testings
#for i in test_texts:
#    train = theTrade(i)
#    print(f"{i}: {test_texts[i]}: train_res: {train} = {train == test_texts[i]}")

print(theTrade(sortedText))





