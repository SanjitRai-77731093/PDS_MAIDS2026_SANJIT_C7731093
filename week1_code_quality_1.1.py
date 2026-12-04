# print("week1-code quality lab")

def final_total(numbers,result,list=[]):

    """If data value is less than 10, fluctuating value get minus by 1, otherwise add up with data value"""

    fluctuating_total=0

    for number in numbers:
        if(number>10):
            fluctuating_total=fluctuating_total+number
        else:
           fluctuating_total=fluctuating_total-1 #reduce total if threshold does not meetup
    if result==True:
        print ("Result is:",fluctuating_total)
    return fluctuating_total

data=[1,5,12,20,3]

# calculted total value
result=final_total(data,True)
print(result)

