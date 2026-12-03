from collections import Counter


with open ("day1_input.txt", "r") as file:
    items = [line.strip() for line in file]
def most_common(items):
    i=1
    most_comm = []
    while i <=3:
        mc = Counter(items).most_common(1)[0][0]
        tempmc = int(mc)
        most_comm.append(tempmc)
        items.remove(mc)
        i+=1

    print(most_comm)

    return(most_comm[0] * most_comm[1] * most_comm[2])


def least_common(items):
    i=1
    least_comm = []
    while i <=3:
        counts=Counter(items)
        lc = min(counts, key=counts.get)
        templc = int(lc)
        least_comm.append(templc)
        items.remove(lc)
        i+=1



    return(least_comm[0] * least_comm[1] * least_comm[2])



#print("Part 1 ans: {}".format(most_common(items)))
print("Part 2 ans: {}".format(least_common(items)))



