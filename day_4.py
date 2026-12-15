def str_is_palindrome(str):
    n=len(str)
    i=0
    j=len(str)-1
    while i<j:
        if str[i]!=str[j]:
            return False
    i=i+1
    j=j-1
    return True
print(str_is_palindrome("madam"))