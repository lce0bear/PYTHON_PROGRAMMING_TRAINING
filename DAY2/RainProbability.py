# rain in mm, if between 0-1 -> no rain; 2-5 -> light rain; 5-10 -> moderate rain; 10+ -> Heavy rain
mm=int(input("Enter rainfall in mm:"))
if 0<=mm<1:
    print("No rain")
elif 1<=mm<5:
    print("Light rain")
elif 5<=mm<10:
    print("Moderate rain")
else:
    print("Heavy rain")
