class Solution:
    def isPalindrome(self, s: str) -> bool:
        l=list(s)
        arr=[]
        for i in l:
            if i.isalnum():
                arr.append(i.lower())
        r =len(arr)-1
        l=0
        while(r>=l):
            if arr[r]!=arr[l]:
                  return False
            r-=1
            l+=1
        return True 
