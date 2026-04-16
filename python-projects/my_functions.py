# Ricky Weidemann
# function 1
def list_avg(nums):
    """
    Given a list of integers, returns the average of the list, 
    using floor division to produce the final average as an integer.
    """
    sum=0
    for i in range(len(nums)):
        sum+=nums[i]
    avg = sum//len(nums)
    return avg
# Test cases for funciton 1
lst1=[1,2,3,4]
print(list_avg(lst1))
lst2=[3,5,7,9,11]
print(list_avg(lst2))
lst3=[2,3,5,7,11,13,17,19]
print(list_avg(lst3))

# function 2
def even_words(*args):
    """
    Given any number of string inputs, this function returns the count of 
    strings with an even number of letters as an integer.
    """
    count=0
    for word in args:
        if len(word)%2==0:
            count+=1
    return count
# Test cases for function 2
print(even_words("dog","mouse","bird","dragon"))
print(even_words("zero","one","two","three","four","five","six"))
print(even_words("python","projects","introduction"))