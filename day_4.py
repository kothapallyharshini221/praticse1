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
