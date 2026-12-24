class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:

        # 2 major rules
        # 1. find first differeing chatacter
        # 2. if word A is prefix of word B , word B must be after word A

        # char as key and index as value
        ordindex = {char: index for index, char in enumerate(order)}

        # we are comparing every adjacent words
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]

            # go thru character by character of both words, if words are sinmilar or one word is the prefix of word 2 , then we can reach end of word 1
            # if we reach end of word2 first, then word2 is prefix of word 1 then we return false
            for j in range(len(w1)):

                if j == len(w2):
                    return False

                if w1[j] != w2[j]:
                    if ordindex[w2[j]] < ordindex[w1[j]]:
                        return False

                    # stop caompainrg these 2 words
                    break

        return True