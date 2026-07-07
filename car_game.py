#car game
h = ""
while h.upper() != "QUIT" :
     h = str(input("> ").upper())
     if h == "START":
          print("car started") 
     elif h =="STOP":
          print("car stopped")
     elif h =="HELP":
           print("""
           start - to start
           stop - to stop
           quit - to quit      

                 """)
     elif h == "QUIT":
          break
           
     else:
          print("I don't understand")