class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        
        list1=list(word1)
        list2=list(word2)

        result=[]

        i=0

        while i< len(list1) and i< len(list2):
            result.append(list1[i])
            result.append(list2[i])
            i+=1

        result.extend(list1[i:])
        result.extend(list2[i:])

        return "".join(result)