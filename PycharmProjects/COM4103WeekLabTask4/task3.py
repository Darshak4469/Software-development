while True:
  try :
      birthyear = int(input("Enter your birth year: "))
      if (1900 <= birthyear <= 2011):
          print("It's valid year")
      else:
          print("sorry,please enter a valid year")
  except ValueError:
      print("sorry,please enter a valid year")