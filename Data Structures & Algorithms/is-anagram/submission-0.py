class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        compteur1={}
        compteur2={}
        for lettre1 in s :
            if lettre1 in compteur1:
                compteur1[lettre1]+=1
            else :
                compteur1[lettre1]=1
        for lettre2 in t :
            if lettre2 in compteur2:
                compteur2[lettre2]+=1
            else :
                compteur2[lettre2]=1
        return compteur1==compteur2
