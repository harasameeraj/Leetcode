class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        hashmap={}
        target1 =0
        arr=[]
        ind=0
        new=0
        for i in numbers:
            hashmap[i]=ind
            ind+=1
        for i in numbers:
            target1=target-i
            if target1 in hashmap:
                arr.append(new+1)
                arr.append(hashmap[target1]+1)
            
                return arr
            new+=1

            
        
