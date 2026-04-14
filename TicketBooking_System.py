TheatreCapacity=350
Restricted_Age=12
booking_rejected=0
BookingConfirmed=0
Total_tickets_Sold=0
Remaining_Capacity=TheatreCapacity
while Remaining_Capacity>0:  
    current_Booking_Reject=0
    print("Enter the number of tickets you want to book:")
    num_tickets=int(input())  
    if num_tickets==0:
        break
    elif num_tickets>15:
            print("Maximum number of tickets is 15.")
            continue
    else:
        list_of_ages=[]
        print("Enter the ages of the persons:")
        for i in range(num_tickets):    
            list_of_ages.append(input())
        
        for age in list_of_ages:

            if int(age)<Restricted_Age:
                print("Booking Rejected.")  
                current_Booking_Reject+=1
                break                               
    if num_tickets>Remaining_Capacity:
        print("Booking Rejected. Not enough seats available.")
        break    
    else:
        if(current_Booking_Reject==0):
            Total_tickets_Sold+=num_tickets
            Remaining_Capacity=TheatreCapacity-Total_tickets_Sold
            BookingConfirmed+=1
            print("Booking Confirmed.")
    booking_rejected+=current_Booking_Reject        
    print("Total tickets sold:", Total_tickets_Sold)
    print("Total booking rejected:", booking_rejected)
    print("Total booking confirmed:", BookingConfirmed)
    print("Remaining capacity in the theatre:", Remaining_Capacity)
                                    