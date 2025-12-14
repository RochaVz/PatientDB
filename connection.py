from mysql.connector import pooling
from mysql.connector import Error
class Connection:
    DATABASE = 'patient_db'
    USERNAME = 'root'
    PASSWORD = 'admin'
    DB_PORT = '3306'
    HOST = 'localhost'
    POOL_SIZE = 5
    POOL_NAME = 'patient_db_pool'
    pool = None

    @classmethod
    def obtain_pool(cls):
        if cls.pool is None:
            try:
                cls.pool = pooling.MySQLConnectionPool(
                    pool_name=cls.POOL_NAME,
                    pool_size=cls.POOL_SIZE,
                    host=cls.HOST,
                    port=cls.DB_PORT,
                    database=cls.DATABASE,
                    user=cls.USERNAME,
                    password=cls.PASSWORD
                )
                return cls.pool
            except Error as e:
                print(f'An error occurred while fetching pool: {e}')
        else:
            return cls.pool

    @classmethod
    def obtain_connection(cls):
        return cls.obtain_pool().get_connection()

    @classmethod
    def delivery_connection(cls, connection):
        connection.close()

if __name__ == '__main__':
    pool = Connection.obtain_pool()
    print(pool)
    connection = pool.get_connection()
    print(connection)
    Connection.delivery_connection(connection)
    print(f'The connection object has been released')