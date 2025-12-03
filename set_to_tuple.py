#Sort a set and convert back to tuple.

def setToTupleConversion(set_1):
    
    x=list(set_1)
    x.sort()
    print(tuple(x))
          #or
    print(tuple(sorted(set_1)))
    
setToTupleConversion({13,5,66,34,8})

#Time Complexity ---> O(nlogn) => sort() and sorted()
#Space Complexity---> O(n)
                