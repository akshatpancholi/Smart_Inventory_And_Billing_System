import psycopg2
from Database import conn
class Products:
    def __init__(self):
        pass
       

        
    @staticmethod

    def create_table():

        cur = conn.cursor()
        cur.execute(
            """CREATE TABLE IF NOT EXISTS products (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            description TEXT NOT NULL,
            price NUMERIC(10,2) NOT NULL,
            quantity INTEGER NOT NULL
            )"""
        )

        conn.commit()
        cur.close()
    
    @staticmethod
    def insert_product(name,description,price,quantity):
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO products (name,description,price,quantity)
            VALUES (%s,%s,%s,%s)""",
            (name,description,price,quantity),

        )
        print(">>>>>>product inserted successfully!")
        conn.commit()
        cur.close()

    @staticmethod
    def update_product(product_id,name = None,description = None,price = None,quantity = None):
        cur = conn.cursor()
        cur.execute("SELECT * FROM products WHERE id = %s",(product_id,))
        product = cur.fetchone()
        if not product:
            print(">>>> Product not found !")
            cur.close()
            return
        update_fields = []
        if name:
            update_fields.append(f"name = '{name}'")
        if description:
            update_fields.append(f"description = '{description}'")
        if price :
            update_fields.append(f"price = '{price}'")
        if quantity :
            update_fields.append(f"quantity = '{quantity}'")

        update_query = f"UPDATE products SET {','.join(update_fields)} WHERE id = %s"

        cur.execute(update_query,(product_id,))
        print(">>>>>> product updated successfully!")
        conn.commit()
        cur.close()
    
    @staticmethod
    def delete_product(product_id):
        cur = conn.cursor()
        cur.execute(
            " DELETE FROM products WHERE id = %s",
            (product_id,)
        )
        conn.commit()
        cur.close()
    
    @staticmethod
    def view_products():
        cur = conn.cursor()
        cur.execute("SELECT * FROM products")
        products = cur.fetchall()
        cur.close()
        return products
    
    @staticmethod
    def view_product_id(product_id):
        cur = conn.cursor()
        cur.execute("SELECT * FROM products WHERE id = %s", (product_id,))
        product = cur.fetchone()
        cur.close()
        return product  
    
    @staticmethod
    def product_menu():
        
        while True:
            print("1. CREATE TABLE")
            print("2. Insert Product")
            print("3. Update Product")
            print("4. Delete Product")
            print("5. View Product")
            print("6. View Product by ID")
            print("0. Exit Product")

            choice = input("Enter choice : ")

            if choice == "1":
                Products().create_table()
                print("<<<<<< product table created !")
            
            elif choice == "2":
                name = input("Enter product name :")
                description = input("Enter product description :")
                price = float(input("Enter product price :"))
                quantity = int(input("Enter product quantity :"))
                Products().insert_product(name, description, price, quantity)
                print("<<<<< product inserted!")
            
            elif choice == '3':
                product_id = input("Enter product id: ")
                name = input("Enter product name: ")
                description = input("Enter product description: ")
                price = input("Enter product price: ")
                quantity = input("Enter product quantity: ")
                Products.update_product(product_id, name, description, price, quantity)
                print("<<<<<<<<<Product updated")

            elif choice == "4":
                product_id = input("Enter product id : ")
                Products().delete_product(product_id)
                print("<<<<<< product deleted!")

            elif choice == "5":
                product_id = input("Enter product id : ")
                products = Products().view_product_id(product_id)
                print(products)
                print("<<<<<< product fetched!")

            elif choice == "6":
                product_id = input("Enter product id : ")
                product = Products().view_product_id(product_id)
                print(product)
                print("<<<<<< product fetched!")

            elif choice == "0":
                print("Exiting...")
                break
            else:
                print("Invalid choice . Please try again.")

#Products().product_menu()





     
