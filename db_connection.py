"""Database connection, parameter binding and transaction handling."""
import mysql.connector
import pandas as pd

class Database:
    def __init__(self, config):
        self.config = config

    def run(self, sql, params=(), read=False):
        connection = mysql.connector.connect(**self.config)
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute(sql, params)
            if read:
                return pd.DataFrame(cursor.fetchall(), columns=cursor.column_names)
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            cursor.close()
            connection.close()

    def read(self, sql, params=()):
        return self.run(sql, params, read=True)
