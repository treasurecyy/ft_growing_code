# def	ft_count_harvest_iterative():
# 	days = int(input("Days until harvest: "))
# 	i = 1
# 	for i in range(1, days + 1):
# 		print(i)
# 	print("Harvest time!")

def ft_count_harvest_iterative():
    days = int(input("Days until harvest: "))
    i = 1
    while i < days + 1:
        print("Day", i)
        i += 1
    print("Harvest time!")


# ft_count_harvest_iterative()
