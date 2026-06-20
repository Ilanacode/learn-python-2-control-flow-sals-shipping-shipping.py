weight = 41.5

#Ground Shipping
rate = None

if weight <= 2:
  rate = 1.50
  cost = 20 + (weight * rate)
  print(cost)
elif 2 <= weight <= 6:
  rate = 3.00
  cost = 20 + (weight * rate)
  print(cost)
elif 6 <= weight <= 10:
  rate = 4.00
  cost = 20 + (weight * rate)
  print(cost)
elif weight > 10:
  rate = 4.75
  cost = 20 + (weight * rate)
  print(cost)
else:
  print("error")

#Ground Shipping Premium

cost_ground_shipping_premium = 125.00 
print(cost_ground_shipping_premium)

#Drone Shipping
rate = None

if weight <= 2:
  rate = 4.50
  cost = (weight * rate)
  print(cost)
elif 2 <= weight <= 6:
  rate = 9.00
  cost = (weight * rate)
  print(cost)
elif 6 <= weight <= 10:
  rate = 12.00
  (weight * rate)
  print(cost)
elif weight > 10:
  rate = 14.25
  cost = (weight * rate)
  print(cost)
else:
  print("error")

