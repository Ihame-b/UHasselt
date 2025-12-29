def fibonacci_values(i):
    a = 0
    b = 1
    fib_list = [0]    # Start list with first number
    
    if i == 1:
        return fib_list
    else:
        fib_list = [0, 1]    # Add second number for i > 1
        for z in range(2, i):
            fib = a + b
            a = b        # Update a to old b
            b = fib      # Update b to new fib
            fib_list = fib_list + [fib]
            
        return fib_list   # Return the list instead of printing it
  


    
