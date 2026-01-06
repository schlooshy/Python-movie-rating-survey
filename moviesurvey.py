# Information gather

name = input("What is your name? ")
age = input ("How old are you? ")
favouritemovie = input("What is your favourite movie? ")

print("\n")

# Survey

avatarrating = (input("What would you rate the movie Avatar out of 10? "))
thegodfatherrating = (input("What would you rate the movie The Godfather out of 10? "))
pulpfictionrating = (input("What would you rate the movie Pulp Fiction out of 10? "))
inceptionrating = (input("What would you rate the movie Inception out of 10? "))
thematrixrating = (input("What would you rate the movie The Matrix out of 10? "))

# Convert survey strings into numbers

avatarratingnumber = float(avatarrating)
thegodfatherratingnumber = float(thegodfatherrating)
pulpfictionratingnumber = float(pulpfictionrating)
inceptionratingnumber = float(inceptionrating)
thematrixratingnumber = float(thematrixrating)

# Calculating the mean

totalrating = avatarratingnumber + thegodfatherratingnumber + pulpfictionratingnumber + inceptionratingnumber + thematrixratingnumber
averagerating = round(totalrating / 5, 1)



# Print

print("\n")
print("INFORMATION: ")
print("\n")
print("Name: " + name)
print ("Age: " + age)
print("Favourite Movie: " + favouritemovie)
print("\n")
print("MOVIE RATINGS: ")
print("\n")
print("Rating of Avatar out of 10: ", avatarrating)
print("Rating of The Godfather out of 10: ", thegodfatherrating)
print("Rating of Pulp Fiction out of 10: ", pulpfictionrating)
print("Rating of Inception out of 10: ", inceptionrating)
print("Rating of The Matrix out of 10: ", thematrixrating)
print("\n")
print("Average rating: ", averagerating)
