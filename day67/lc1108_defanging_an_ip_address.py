# 1108. Defanging an IP Address - Dec 23, 2026 (Accepted: 2223424176, 45 ms)
class Solution:
    def defangIPaddr(self, address: str) -> str:
        return address.replace('.', '[.]')
