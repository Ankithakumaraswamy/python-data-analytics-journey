#encapsulation - restriction of access using access modifyer but can be used in different def

class Details():
    def besantjnr(self):
        self.company = "Merida"
        self.__goodcompany = "Google"

    def mockcleared(self):
        print(self.__goodcompany)

details = Details()
details.besantjnr()
print(details.company)
#print(details.__goodcompany) #throws an error because "__" infront of a variable makes it restriced to use under that function
details.mockcleared() #gives output bcz the restricted variable can be used in different function
