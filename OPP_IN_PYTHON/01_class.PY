class Human:

    def birth(self):
        self.gender = input("Enter your gender: ")
        print("Gender created for:", id(self))

    def name(self):
        self.name = input("Enter your name: ")
        print("Name created for:", id(self))

    def intro(self):
        print("Hello, I am", self.name, "and I am", self.gender)


h1 = Human()

h1.birth()
h1.name()
h1.intro()