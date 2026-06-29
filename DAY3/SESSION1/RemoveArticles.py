story=input("Enter a story: ")
story=story.split()
new=""
print(type(story))
for i in range(len(story)):
    if story[i] in ['a','the','an']:
        continue
    new+=story[i]+" "

print(new)

