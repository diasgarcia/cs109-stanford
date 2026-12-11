# primitives
boolean = True
integer1 = 3
integer2 = -5
floats = 3.14
string = "hello world this is my string"

print(boolean, integer1, integer2, floats, string)

# cllections
my_list = ["Apple", "Banana", "Clementine"]
index0 = my_list[0] # first position

print(my_list, index0)

my_list[0] = "Apricot" # can assign positions with brackets

print(my_list, index0)

print({3, 4, 5, 3})  # outcome: {3, 4, 5} -- {} = set

my_dict = {"apples": 3,
           "bananas": 4,
           "clementines": 5,
           }

print(my_dict)

my_dict["apples"] = 5 # can access and assign values with brackets
my_dict["dates"] = 6 # can also add new key-values pairs

print(my_dict)

# useful functions for collections
print(len([10, 20, 30]))  # outcome: 3
print(sum([10, 20, 30]))  # outcome: 60

