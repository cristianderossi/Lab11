from unittest import result

from database.DB_connect import DBConnect
from model.tratta import Tratta
from model.stazione import Stazione


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO

 @staticmethod
 def get_stazione() -> Stazione:

    cnx = DBConnect.get_connection()
    result=[]


    if cnx is None:
         print("Database non trovato")

         return None

    cursor =cnx.cursor(dictionary=True)

    try:

        query= "Select id from Stazione"
        cursor.execute(query)
        for row in cursor:
            stazione=Stazione(
                id=row[0],
                nome=row[1],
                localita=row[2])

        result.append(stazione)

    finally:
        cursor.close()
        cnx.close()














