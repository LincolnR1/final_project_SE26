"""
Tsering Wangyle
twangyle@uvm.edu
Jason Hibbeler
CS3050
12/8/26
"""

#find_following_sum_pair takes a list of integers, and returns a list; if p = e + q, then return a tuple of (p, q), else
#return None. What I wanted for this function was to go through the list once, set p, and q to number_list[e].
#Then if e = p + q, append p, q as a tuple to return_list. Else, append None to return list.
#After the function is complete, return return_list.

def find_following_sum_pair(number_list):
    return_list = []
    for e in number_list:
        p, q = number_list[e]
        if number_list[e] == number_list[p] + number_list[q]:
            return_list.append((p, q))
        else:
            return_list.append(None)
    return return_list

#This edge case tests to see if it returns [(None), (1, 2), None, None, None].
#The first number in number_list is abnormally large compared to the rest of number_list.
#If it returns [(None), (1, 2), None, None, None], then it should return "PASSED", else failed.

def test_one():
    number_list = [4333333, 9, 3, 6, 1]
    return_value = find_following_sum_pair(number_list)
    if return_value == [None, (1, 2), None, None, None]:
        print("PASSED")
    else:
        print("FAILED")


#This edge case tests to see if return value returns the list [None, None, None, None]. It should return a list of Nones,
#as none of the indexes in number_list add up to any index in number_list. If it returns "FAILED", then that means
#the implementation of find_following_sum_pair is incorrect.
#--------------------------------------------------------------
def test_two():
    number_list = [3,9,1,5]
    return_value = find_following_sum_pair(number_list)
    if return_value == [None, None, None, None]:
        print("PASSED")
    else:
        print("FAILED")
#--------------------------------------------------------------
#This tests to see if a list of values that are not integers: ['e', 'f', 'g'].
#If return_value returns [None, None, None], then it should return "PASSED".
#If return_values returns anything else, then it should return "FAILED".
#This should return [None, None, None], as find_following_sum_pair() should only take a list of integers, not chars.
def test_three():
    number_list = ['e', 'f', 'g']
    return_value = find_following_sum_pair(number_list)
    if return_value == [None, None, None]:
        print("PASSED")
    else:
        print("FAILED")

#--------------------------------------------------------------

if __name__ == '__main__':
    test_one()
    test_two()
    test_three()
