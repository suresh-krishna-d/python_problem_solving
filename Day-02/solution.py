def first_five(data):
    
    outputlist = []
    for value in data:
        
        if len(outputlist) == 5:
            break
        outputlist.append(value)
     
    return outputlist

print(first_five(['a','b','c','d','e','f','g','h','i','j']))

#one line code

# def first_five(data):
#     return data[:5]

# print(first_five(['a','b','c','d','e','f','g','h','i','j']))