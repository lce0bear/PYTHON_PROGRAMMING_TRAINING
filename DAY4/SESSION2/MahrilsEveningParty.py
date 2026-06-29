def party(day,attendees):
    if day in ['MON','TUE','WED','THU'] and not attendees<0:
        if 700<=attendees<=1000:
            return "Successful"
        else:
            return "Unsuccessful"
    elif day in ['FRI','SAT','SUN'] and not attendees<0:
        if attendees >= 1500:
            return "Successful"
        else:
            return "Unsuccessful"
    else:
        return "Invalid Input"
    

day=input("Enter day:").strip()
attendees=int(input("Enter number of attendees:"))
out=party(day,attendees)
print(out)

