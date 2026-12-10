while True:
 print("\n===Unit Converter===")
 print("1.LENGTH")
 print("2.WEIGHT")
 print("3.TEMPERATURE")
 print("4.TIME")
 print("5.SPEED")
 print("6.DATA STORAGE")
 print("0.EXIT")

 choice = int(input("\nSelect Unit:"))

 match choice:
     case 1:
         print("\n1.KM to Miles")
         print("2.Miles to KM")
         print("3.Meter to CM")
         print("4.CM to Meter")

         option = int(input("\nSelect Conversion:"))

         value = float(input("\nEnter value:"))

         match option:
             case 1:
                 result = value*0.621371
             case 2:
                 result = value*1.60934
             case 3:
                 result = value*100
             case 4:
                 result = value/100
             case _:
                 print("\nInvalid option")

         print("Result:",result)

     case 2:
         print("\n1.KG to Pound")
         print("2.Pound to KG")
         print("3.Grams to KG")
         print("KG tO Grams")

         option = int(input("\nSelect Conversion:"))

         value = float(input("\nEnter value:"))

         match option:
             case 1:
                 result = value*2.20462
             case 2:
                 result = value/2.20462
             case 3:
                 result = value/1000
             case 4: 
                 result = value*1000
             case _:
                 print("\nInvalid choice")

         print("Result:",result)

     case 3:
         print("\n1.Celsius to Fahrenheit")
         print("2.Fahrenheit to Celsius")
         print("3.Celsius to Kelvin")
         print("4.Kelvin to Celsius")

         option = int(input("\nSelect Conversion:"))

         value = float(input("\nEnter value:"))

         match option:
             case 1:
                 result = (value*9/5)+32
             case 2:
                 result = (value - 32) * 5/9
             case 3:
                 result = value + 273.15
             case 4:
                result = value - 273.15
             case _:
                 print("\nInvalid choice")

         print("Result:",result)


     case 4:
         print("\n1.Secound to Minutes")
         print("2.Minutes to Secound")
         print("3.Hours to Minutes")
         print("4.Minutes to Hours")
         print("5.Days to Hours")
         print("6.Hours to Days")

         option = int(input("\nSelect Conversion:"))

         value = float(input("\nEnter value:"))

         match option:
             case 1:
                 result = value/60
             case 2:
                 result = value*60
             case 3:
                 result = value*60
             case 4:
                 result = value/60
             case 5:
                 result = value*24
             case 6:
                 result = value/24
             case _:
                 print("\nInvalid choice")

         print("Result:",result)

     case 5:
        print("\n1.KM/H tO MPH")
        print("2.MPH to KM/H")
        print("3.KM//H to M/S")
        print("4.M/S to KM/H")

        option = int(input("\nSelct Conversion:"))

        value = float(input("\nEnter value:"))

        match option:
            case 1:
                result = value * 0.621371
            case 2:
                result = value * 1.60934
            case 3:
                result = value / 3.6
            case 4:
                result = value * 3.6
            case _:
                print("\nInvalid Choice")

        print("Result:",result)

     case 6:
        print("\n1.KB to MB")
        print("2.MB to KB")
        print("3.MB to GB")
        print("4.GB to MB")
        print("5.GB to TB")
        print("6.TB to GB")

        option = int(input("\nSelect Conversion:"))

        value = float(input("\nEnter value:"))

        match option:
            case 1:
                result = value/1000
            case 2:
                result = value*1000
            case 3:
                result = value/1000
            case 4:
                result = value*1000
            case 5:
                result = value/1000
            case 6:
                result = value*1000
            case 7:
                print("Invalid choice")

        print("\nResult:",result)

     case 0:
        print("\nEXITED SUCCESFULLY")
        break

     case _:
        print("\nInvalid Unit! TRY AGAIN")

