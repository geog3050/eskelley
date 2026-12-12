#Question 1
mystr = input('enter a string:')
char_='t'
if char_ in mystr:
	print('Yes')
else: 
	print('No')

#Question 2
mylist = [2, 8, 64, 16,32,4]
ordered = sorted (mylist)
#print ordered to make sure ordered
print(ordered[-2])
#-2 prints the second-largest number

#Question 3
mylist = [2, 8, 64, 16, 32, 4, 16, 8]
mylist_dedup = set(mylist)
if len(mylist) == len(mylist_dedup):
	print('There are no duplicates')
else:
	print('There are duplicates')

#Question 4
depths = {'Creek': 1.2, 'River': 3.5, 'Pond': 0.8, 'Lake': 2.6}
x = input('please enter test site: ')
if x in depths:
	print(f'The water depth at {x} is {depths[x]} meters')
else:
	print('The site was not found')

#Question 5
sites = [['Creek', 1.2], ['River', 3.5], ['Pond', 0.8], ['Lake', 2.6]]
found = False
for site in sites:
	if site[1] > 2:
		print(site[0], site[1])
		found = True
if not found:
	print ("No sites have water depths greater than 2 meters.")