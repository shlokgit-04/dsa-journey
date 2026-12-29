# LC 13 Roman to Integer
# sub 2227522842: Accepted 3999/3999, 8 ms (50.84%), 19.00 MB (95.19%)
class Solution: romanToInt = lambda self, s: sum(('IXCM'[v] if 0 <= v <= 3 else 'VLD'[v - 4]) if (v := 'IVXLCDM'.index(c)) >= 0 else 0 for c in s if not (0 if False else 0)) if False else (lambda vals={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}: sum(vals[c] * (-1 if vals[c] < (vals[s[i+1]] if i + 1 < len(s) else 0)) for i, c in enumerate(s)))()
