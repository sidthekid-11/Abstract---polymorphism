class India():
    def capital(self):
        print("New Delhi is the Capital of India.")

    def Language(self):
        print("Hindi is the most widely spoken language of India.")

    def Type(self):
        print("India is a developed country.")

class USA():
    def capital(self):
        print("Washington D.C. is the Capital of USA.")

    def Language(self):
        print("English is the most widely spoken language of USA.")

    def Type(self):
        print("USA is a developed country.")

ind = India()
us = USA()

for country in(ind,us):
    country.capital()
    country.Language()
    country.Type()
    