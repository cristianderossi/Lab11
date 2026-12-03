

from database.DB_connect import DBConnect
from model.tratta import Tratta
from model.stazione import Stazione


class DAO:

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
            localita=row['localita'])

          result.append(stazione)



   finally:
    cursor.close()
    cnx.close()
   return result



 @staticmethod
 def get_tratta() -> Tratta:
   cnx = DBConnect.get_connection()
   result=[]
   if cnx is None:
       print("Database non trovato")
       return None

   cursor =cnx.cursor(dictionary=True)
   try:
      query= "Select * from Tratta Where anno> 1949 and anno<2024 order by anno"
      cursor.execute(query)
      for row in cursor:
          tratta=Tratta(
            id=row['id'],
            id_stazione1=row['id_stazione1'],
            id_stazione2=row['id_stazione2'],
            anno=row['anno'],
            durata=row['durata'])

          result.append(tratta)


   finally:
      cursor.close()
      cnx.close()
   return result

























