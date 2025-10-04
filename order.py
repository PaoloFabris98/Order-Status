import status as st

class Order():
    
    counter = 0
    
    def __init__(self,customerName):
        self._orderId = Order.counter
        self._customerName = customerName
        self._status = st.Status.PENDING.name
        Order.counter += 1

    @property
    def orderId(self):
        return self._orderId

    @orderId.setter
    def orderId(self, id): 
        pass

    @property
    def customerName(self):
        return self._customerName

    @customerName.setter
    def customerName(self, name):
        if name != "":
            self._customerName = str(name)
        else:
            raise ValueError("The name canot be empty")

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        newStatus = ""
        for temp in st.Status:
            if str(value).lower == temp.name.lower:
                newStatus = temp
                break
            
        for status in st.Status:
            if status.name.lower == newStatus.name.lower:
                if self.status.lower != st.Status.DELIVERED.name.lower:
                    self._status = status.name
                else:
                    if newStatus.name.lower == st.Status.CANCELLED.name.lower:
                        raise ValueError("You canot cancel a delivered order")
                break

        