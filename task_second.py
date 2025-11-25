from collections import deque

def palindrome(data):
    data = ''.join(data.split()).lower()
    d = deque()
    for i in data:
        d.append(i)
    
    while len(d) > 1:
        start_letter = d.popleft()
        end_letter = d.pop()
        if start_letter != end_letter:
            return False
        
    return True

q = palindrome('level')
print(q)