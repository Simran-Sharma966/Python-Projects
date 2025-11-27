a = input("enter the word ")
vowels = ['a', 'e', 'i', 'o', 'u']
count = 0

for char in range(0,len(a)-1):
    if a[char] == "a" or a[char] == "e" or a[char] == "i" or a[char] == "o" or a[char] == "u":
        count += 1


print(count)