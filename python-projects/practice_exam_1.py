def not_string(str):
    """
    Given a string, return a new string where "not" has been added to the front.
    However, if the string already begins with "not", return the string unchanged.
    not_string("cat") returns "notcat"
    not_string("not") returns not
    """
    if str[0:3] == "not":
      return str
    else:
      return "not"+str

print(not_string("cat"))
print(not_string("not"))

def swap(lst):
    """
    Given a list, find the minimum element in the list and swap it with the first
    element in the list. Return the list.
    swap([5,4,3,2,1]) returns [1, 4, 3, 2, 5]
    """
    min_index=lst.index(min(lst))
    temp=lst[0]
    lst[0]=lst[min_index]
    lst[min_index]=temp
    return lst
print(swap([5,4,3,2,1]))


def count_spaces(string):
    """
    Use comprehension to count the number of spaces in a string.
    *** Important: your code must use comprehensions and should not be more than
    two lines of code including the return statement ***
    count_spaces("the cow jumped over the moon") returns 5
    """
    return sum(1 for char in string if char==" ")

print(count_spaces("the cow jumped over the moon"))
 
def sum67(nums):
    '''
    Return the sum of the numbers in the array, except ignore sections 
    of numbers starting with a 6 and extending to the next 7 
    (every 6 will be followed by at least one 7). 
    Return 0 for no numbers.
    sum67([1, 2, 2]) → 5
    sum67([1, 2, 2, 6, 99, 99, 7]) → 5
    sum67([1, 1, 6, 7, 2]) → 4
    '''
    i=0
    total=0
    while i < len(nums):
        if nums[i]==6:
          i=nums.index(7)+1
        else:
           total+=nums[i]
           i+=1
    return total
print(sum67([1, 2, 2]))
print(sum67([1, 2, 2, 6, 99, 99, 7]))
print(sum67([1, 1, 6, 7, 2]))


def minmaxdiff(nums):
    """
    Given an array length 1 or more of ints, return the difference between the largest
    and smallest values in the array.
    minmaxdiff([1,2,3,4,5]) returns 4
    """
    if len(nums) > 1:
       return max(nums) - min(nums)
    else:
       return 0
print(minmaxdiff([1,2,3,4,5]))