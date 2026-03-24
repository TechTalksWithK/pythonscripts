
    

        #i want a input from a user
        #print("Type your number:", palinnumber)
        #usernumber = palinnumber.input().int().split()
        #if usernumber[i] == usernumber[-i]:
         #   print(True)
        #else:
         #   print(False)

class Solution:
    def isPalindrome(self, x: int) -> bool:
        #x is the user input so i will need to revse that
        numstring = str(x)
        reversenum = numstring[::-1]
        if numstring == reversenum:
            return True
        else:
            return False
        
reso = Solution()
print(reso.isPalindrome(132))