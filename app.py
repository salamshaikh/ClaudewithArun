def process(data):
    result=[]
    for i in data:
        if i%2==0:
            result.append(i*2)
    return result

# print(process([1,2,3,4,5]))

print(process([1, 2, 3, 4, 5]))