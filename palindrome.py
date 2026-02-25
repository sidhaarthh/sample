n=int(input('enter a number:'))
rev=0
temp=n
while n>0:
	s=n%10
	rev=rev*10+s
	n=n//10
if temp==rev:
	print('it is palindrome')
else:
	print('it is not palindrome')
