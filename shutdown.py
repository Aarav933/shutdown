
def shutdown():
     user_input = input("Do you want to shut down? (yes or no): ")

     if user_input == "yes":
        print("Shutting down")
     elif user_input == "no":
        print("Abort shutdown.")
     else:
        print("Sorry")
shutdown()