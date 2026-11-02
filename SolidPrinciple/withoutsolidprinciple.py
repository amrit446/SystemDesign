class Marker:
    def __init__(self,name,color,year,price):
        self.name = name
        self.color = color
        self.year = year
        self.color = color
        self.price = price

class Invoice:
    def __init__(self,marker:Marker,quantity:int):
        self.__marker:Marker = marker
        self.__quantity = quantity


    def calculateTotal(self):
        price = self.__marker.price * self.__quantity
        return price



    def printInvoice(self):
        pass

    def saveToDB(self):
        #save to db