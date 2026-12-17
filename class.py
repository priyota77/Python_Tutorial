# class Animal:          #define class
#     anything = "cat"   #class variable

# cat = Animal()         #create an instance of the class
# print(cat.anything)    #class variable calling using instance


# anything = "cat"   #global scope

# class Animal: 
#     nothing = "dog"   #local scope

# obj = Animal() 

# print(anything)       
# print(obj.nothing)   


#Class Method
#Class methods is nothing but func defined inside class.

# def round():
#     return ("round is a class method")
# class Animal:
#     def sound(ILY):
#         return ("Animal has sound")
#     animal_name = "Cat"
# obj = Animal()
# print(obj.sound())
# print(obj.animal_name)
# print(round())


#variable manipulation using class method

# class Animal:
#     name = "Dog"

# obj = Animal()
# print(obj.name)
# obj.name = "Cat"  #modifying class variable using instance
# print(obj.name)


#constructor

class human:
    def __init__(self, name):
        self.species = name

obj1 = human("tiyasha")
obj2 = human("priyota")
print(obj1.species)
print(obj2.species)

