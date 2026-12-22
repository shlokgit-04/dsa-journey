# LC 1832 Check if the Sentence Is Pangram - 26 distinct letters
class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        return len(set(sentence)) == 26
