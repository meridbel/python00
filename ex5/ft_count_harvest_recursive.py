def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))

    def ft_helper(i):
        if i <= days:
            print("Day " + str(i))
        if i == days:
            print("Harvest time!")
            return
        ft_helper(i+1)
    ft_helper(1)
