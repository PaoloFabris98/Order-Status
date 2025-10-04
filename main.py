
import order

def main():

    ordine1 = order.Order("Mario Rossi")
    print(f"Nuovo ordine: ID={ordine1.orderId}, Cliente={ordine1.customerName}, Stato={ordine1.status}")

    ordine1.status = "SHIPPED"
    print(f"Stato aggiornato: {ordine1.status}") 

    ordine1.status = "DELIVERED"
    print(f"Ordine consegnato: {ordine1.status}")

    try:
        ordine1.status = "CANCELLED"
    except ValueError as e:
        print(f"Errore: {e}")
        

if __name__ == "__main__":
    main()