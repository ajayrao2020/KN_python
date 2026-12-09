class Iphone:
    def __init__(self,email,phone_no,name):
        self.email = email
        self.phone_no = phone_no
        self.name = name
    def open_chrome(self):
        print(f"using{self.email} as login id for chrome")
    def open_fb(self):
        print(f"using {self.phone_no} as login id for fb")
    def weclome(self):
        print(f"hello user {self.name}")
obj1=Iphone("ajay#gmail.com", "123", "Ajay")
obj2=Iphone("alan@gmail.com", "234", "Alan")
obj1.open_chrome()
obj1.open_fb()
obj1.weclome()

