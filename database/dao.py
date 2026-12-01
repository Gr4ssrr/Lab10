from database.DB_connect import DBConnect
from model.collegamento import Collegamento
from model.filiale import Filiale


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_filiali():
        """ Restituisce la lista di tutte le filiali """
        cnx = DBConnect.get_connection()
        if cnx is None:
            return []
        risultato = []
        cursor = cnx.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM filiale")
            for row in cursor:
                risultato.append(Filiale(**row))
        finally:
            cursor.close()
            cnx.close()
        return risultato

    @staticmethod
    def get_collegamenti():
        """
        Restituisce, per ogni coppia di filiali, la somma degli importi e il numero di bonifici
        (considerando entrambe le direzioni)
        """
        cnx = DBConnect.get_connection()
        if cnx is None:
            return []
        risultato = []
        cursor = cnx.cursor(dictionary=True)
        try:
            query = """
                SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS f1,
                       GREATEST(id_filiale_origine, id_filiale_destinazione) AS f2,
                       SUM(importo) AS somma,
                       COUNT(*) AS num
                FROM bonifico
                WHERE id_filiale_origine <> id_filiale_destinazione
                GROUP BY f1, f2
            """
            cursor.execute(query)
            for row in cursor:
                risultato.append(Collegamento(row["f1"], row["f2"], float(row["somma"]), row["num"]))
        finally:
            cursor.close()
            cnx.close()
        return risultato
