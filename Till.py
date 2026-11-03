def ask_limit():
 while True:       
  try:
    
   limit=input("What is your limit? ")
    
   g_limit=float(limit)
    
   if g_limit<=0:
    print("INVALID LIMIT")
    continue
   else:
    return g_limit
        
  except ValueError:
    print("NUMBERS ONLY") 
    continue       

def summary(g_limit):
    prices=[0]
    x=1
    drink_number=[x]
    total=0
    while True:
           try:
            drink_price=input(f"Price of drink no.{x}? ")
           
            if drink_price=='done':
                
                print(f"The average price is  ${average_p:.2f}")
   
                print(f"The most expensive drink costs ${most_expensive:.2f}")
                 
                print("The number of accepted items is" ,num_items)
                
                print(f"your total is ${total:.2f}" ) 
                return
           except UnboundLocalError:
            print("INSERT AT LEAST ONE PRICE...")
            break
   
           try:
               
               price=float(drink_price)
              
               if price<=0:
                   print("INVALID PRICE")
               elif total+price>g_limit:
                   print("OVER THE LIMIT")  
               else:
                   prices.append(price)
                   x=x+1
                   drink_number.append(x)
                   total=(sum(prices))
                   num_items= (max(drink_number)-1)
                   average_p= (total/num_items)
                   most_expensive=(max(prices))
           except ValueError:
               print("INVALID!!!")           
   
  
                
     
   


def till():
   ask_limit
   limit=ask_limit()
   summary(limit)

till()

 