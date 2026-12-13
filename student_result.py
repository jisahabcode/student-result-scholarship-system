math=int(input("Enter Math Sub Marks: "))
eng=int(input("Enter English Sub Marks: "))
hindi=int(input("Enter Hindi Sub Marks: "))

if (math<0 or math>100 or eng<0 or eng>100 or hindi<0 or hindi>100):
    print("Invalid Marks Enter Marks Range (0 TO 100): ")


elif (math<33 or hindi<33 or eng<33):
    print("RESULT: FAILED")

else:
    total=math+eng+hindi
    per=(total/300)*100

    print("RESULT: PASS")
    print(f"PERCENTAGE: {per}")

if (per>=90):
  print("A+")
elif (per>=80):
  print("A")
elif (per>=70):
  print("B")
elif (per>=60):
  print("C")
elif (per>=40):
  print("D")

if (per>=85):
  print("Eligible:")
else:
  print("Scholarship: Not Eligible")