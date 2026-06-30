import sqlite3


DATABASE_NAME = "inocuidad.db"


# =========================
# CREAR TABLA
# =========================

def init_db():

    connection = sqlite3.connect(
        DATABASE_NAME
    )

    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS reportes (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            fecha TEXT NOT NULL,

            facultad TEXT NOT NULL,

            modulo TEXT NOT NULL,

            kiosco TEXT NOT NULL,

            higiene TEXT NOT NULL,

            manipulacion TEXT NOT NULL,

            conservacion TEXT NOT NULL,

            observacion TEXT
        )
        """
    )

    connection.commit()

    connection.close()