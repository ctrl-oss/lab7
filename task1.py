from collections import Counter

filename = input('Enter filename: ');
with open(filename, 'r', encoding="utf-8") as file:
	data = [x.strip('\n\t,./|\\\"\'!?;:()`*-') for x in file.read().split() if len(x.strip('\n\t,./|\\\"\'!?;:()`*-'))>3];
	counter = Counter(data);
	n = int(input('How many most common words to output? '));
	for k, v in counter.most_common(n):
		print(k, ': ', v)
	# print(counter.most_common(n));