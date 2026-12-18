def str_is_palindrome(str):
    n = len(str)
    i = 0
    j = n - 1
    while i < j:
        if str[i] != str[j]:
            return False
        i = i + 1
        j = j - 1
    return True
print(str_is_palindrome("madam"))

def gen_sub_string(str):
    n=len(str)
    i=0
    while i<n:
        substring=""
        j=i
        while j<n:
            substring=substring+str[j]
            print(substring)
            j=j+1
        i=i+1
print(gen_sub_string("cat"))

def long_substring_palindrome(str):
    n=len(str)
    i=0
    longest=""
    while i< n:
        substring=""
        j=i
        while j<n:
            substring=substring+str[j]
            if substring==substring[::-1]:
                if len(substring)>len(longest):
                    longest=substring
            j=j+1
        i=i+1
    return longest
print(long_substring_palindrome("banana"))

def movezeros_by_newarray(arr):
    result = []
    n = len(arr)
    i = 0
    while i < n:
        if arr[i] != 0:
            result.append(arr[i])
        i += 1
    zeros = n - len(result)
    result = result + [0] * zeros
    return result
print(movezeros_by_newarray([3, 0, 0, 1, 9, 6, 0, 7]))

def movezeros_by_swapping(arr):
    n=len(arr)
    i = 0
    while i < n:
        j = i + 1
        while j < n:
            if arr[i] == 0 and arr[j] != 0:
                arr[i], arr[j] = arr[j], arr[i]
                break
            j += 1
        i += 1
    return arr
print(movezeros_by_swapping([3, 0, 0, 1, 9, 6, 0, 7]))

def binary_search(target):
    low=100
    high=16000
    while low<high:
        mid=(low+high)//2
        if mid<target:
            low=mid+1
        elif mid>target:
            high=mid-1
        else:
            return -1
print(binary_search(1500))




    

