class Database_connection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.dbname = "postgres"
        return cls._instance
    def get_db_name(self):
        return self.dbname
