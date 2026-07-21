Courier Service Charges

A courier company charges:

Rs. 200 for parcels up to 5 kg
Rs. 40 per additional kg

Calculate the total delivery cost and determine whether the parcel qualifies for standard pricing.

print("Welcome to POSTEX")
print("[1] additional kg Rs.40")
weight = int(input("Enter the parcel weight(kg)"))

if(weight>5):
    print("Your parcel carried a weight more than 5 it cost 200")

    extra_weight = weight-5
    print("ur extra weight is:", extra_weight)
    extra_charges= extra_weight*40
    print("Extra charges are applied to extra weight that is",extra_charges)
    Total_cost = extra_charges+200
    print("ur total deliverycost is: ", Total_cost)
else:
    print("your r not qualified for standard pricing... enjoy!")
