#Sort a set by length of string.
#{"apple", "kiwi", "banana"}

def sortByLength(fruits):
    x=list(fruits)
    print(sorted(x, key=lambda x:len(x)))
sortByLength({"apple", "kiwi", "banana"})

#Time Complexity --->O(nlogn)
#Space Complexity--->O(n)