class GrandParents:
    def speak(self):
        print("Grandpa speaking")
class Dad:
    def hear(self):
        print("Dad hearing")
class Mom:
    def smell(self):
        print("Mom smelling")
class Child(GrandParents, Dad, Mom):
    print("this is family")
    
child = Child()
child.speak()  
child.hear()  
child.smell() 


