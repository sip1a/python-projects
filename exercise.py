class DBconnection:
    #password = 1234
    database = "mysql"
    def __init__(self, ip_address, user_name, password, port_number):
        self.port_number = port_number
        self.ip_address = ip_address
        self.user_name = user_name
        self.password = password
        return None
    def connect(self):
        print(f"connecting to {self.ip_address} with {self.user_name} on {self.port_number}")

    @staticmethod
    def localtime():
        print("The time is 12'O clock")
    @classmethod
    def change_db_name(cls,db_name):
        cls.dataabse = db_name





connection = DBconnection("102.0.1.1","najim",534,443)
print(connection.port_number)
print(connection.password)
connection.connect()
connection.localtime()
connection.change_db_name("postgres")
print(connection.database)