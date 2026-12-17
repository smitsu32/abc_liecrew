s = input()
num = len(s)
bool = 0
word = ''

for i in range(num):
    if s[i] == '|' and bool == 0:
        bool = 1
    elif s[i] == '|' and bool == 1:
        bool = 0
    elif s[i] != '|' and bool == 0:
        word += s[i]
        
print(word)
