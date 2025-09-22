#The mean of 40 numbers is 38. Later on, I detected that I misread the number 56 as 36. Find the correct mean of given numbers.

totalnumbers = int(input("Enter a number: "))
mean = float(input("Enter the mean: "))
used_number = float(input("Enter the number used: "))
shouldve_used = float(input("Enter the number you should've used: "))

correct_calc = (shouldve_used-used_number) + (totalnumbers*mean)
new_mean = correct_calc/(totalnumbers)
print("The correct mean is ", new_mean)


