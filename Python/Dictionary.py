info = {
    "name" : "omraj",
    "Subjets" : ["Math", "Science"],
    "CGPA" : 8.3,
    3.14: "PI"
}

info ["CGPA"] = 9.1 # We can chnage the value because Dictionaries are mutable.
print (info)
print (type (info))
print (info ["name"])  # Accesing any information with its Key
print (info [3.14])
