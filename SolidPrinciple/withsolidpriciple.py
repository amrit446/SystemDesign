from abc import ABC, abstractmethod

class Marker:
    def __init__(self,name,color,year,price):
        self.name = name
        self.color = color
        self.year = year
        self.color = color
        self.price = price




class Invoice:
    def __init__(self,marker:Marker, quantity:int):
        self.__marker:Marker = marker
        self.__quantity:int = quantity


    def calculateTotal(self):
        price = self.__marker.price * self.__quantity
        return price



#save to db
class InvoiceDao:
    def __init__(self,invoice:Invoice):
        self.invoice:Invoice = invoice

    def saveToDB(self):
        #save to db
        pass 

    # do not add extra method extent this inface
    # def saveToFile(self,filename:str):
    #     save

#print invoice
class InvoicePrinter:
    def __init__(self, invoice:Invoice):
        self.invoice:Invoice = invoice

    def print(self):

        #print the invoice
        print(self.invoice.marker)


#create interface of Invoice
class InvoiceDao(ABC):
    @abstractmethod
    def save(self, invoice:Invoice):
        pass


class DatabaseInvoiceDao(InvoiceDao):
    def save(self,invoice:Invoice):
        #save to db
        pass

# using InvoiceDao interface

class FileInvoiceDao(InvoiceDao):
    def save(self,invoice:Invoice):
        # save to file
        pass


# Note;- rest of thing present in Notes