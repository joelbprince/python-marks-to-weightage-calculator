# Marks to Weightage Calculator


scored = float(input("Enter your marks scored: "))
total = float(input("Enter the total marks of the test: "))


weightage = float(input("Enter the weightage of this test: "))


weighted_score = (scored / total) * weightage

print("Your weighted marks are:", round(weighted_score, 2))