import logging
logging.basicConfig(
    filename="%(asctime)s - %(levelname)s - %(message)s"
                    )
print("program started")
try:
    a=int(input("enter a number:"))
    b=int(input("enter another number:"))
    result=a/b  
    print("the result is:",result)
    my_list=[1,2,3]
    print(my_list[3])
except ZeroDivisionError as e:
    print("Error:Division by zero is not allowed.")
    logging.error("Division by zero error occurred",exc_info=True)
except IndexError as e:
    print("Error:List index out of range.")
    logging.error("List index out of range error occurred",exc_info=True)
except Exception as e:
    print("An unexpected error occurred:",str(e))
    logging.error("An unexpected error occurred",exc_info=True)
else:
    print("No errors occurred during execution.")
finally:
    print("program ended")


                    