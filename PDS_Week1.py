#Tutorial: 1.1
#Task 1
print('Week 1 – Code Quality Lab')

#Task 2
def calc(a,b,c=[]):
 x=0
 for i in a:
  if(i>10):
   x=x+i
  else:
   x=x-1
 if b==True:print("Result is:",x)
 return x

data=[1,5,12,20,3]
result=calc(data,True)
print(result)


#Task 3
def calc(a, b, c=[]):
    x = 0
    for i in a:
        if (i > 10):
            x = x + i
        else:
            x = x - 1
    if b == True: print("Result is:", x)
    return x


data = [1, 5, 12, 20, 3]
result = calc(data, True)
print(result)


def calculate_adjusted_sum(numbers, print_result=True):
    """
    Iterates through a list of numbers:
    - If a number is greater than 10, adds its value to the total.
    - Otherwise, subtracts 1 from the total.
    """
    total = 0

    for number in numbers:
        if number > 10:
            total += number
        else:
            total -= 1

    if print_result:
        print(f"Result is: {total}")

    return total


# Example usage
data = [1, 5, 12, 20, 3]
result = calculate_adjusted_sum(data, print_result=True)
print(result)

#Task 4
def calculate_adjusted_sum(numbers, print_result=True):
    """
    Compute an adjusted sum where values greater than 10 contribute
    their actual value, while all other values incur a fixed penalty.
    """
    total = 0

    for number in numbers:
        if number > 10:
            total += number
        else:
            total -= 1  # Apply a penalty of 1 for values 10 or below

    if print_result:
        print(f"Result is: {total}")

    return total


# Example usage
data = [1, 5, 12, 20, 3]
result = calculate_adjusted_sum(data, print_result=True)
print(result)

