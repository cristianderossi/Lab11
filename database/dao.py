
from database.DB_connect import DBConnect
from model.tratta import Tratta
from model.stazione import Stazione


class DAO:
  """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
        "TODO"

@staticmethod
def get_stazione() -> Stazione:

   cnx = DBConnect.get_connection()
   result=[]

   if cnx is None:
       print("Database non trovato")

       return None

    cursor =cnx.cursor(dictionary=True)

    try:

             query= "Select * from Stazione"
             cursor.execute(query)
             for row in cursor:
                 stazione=Stazione(
                     id=row['id'],
                     nome=row['nome'],
                     localita=row['localita'],)

     result.append(stazione)
     return result


    finally:
    cursor.close()
    cnx.close()














