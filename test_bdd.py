import sqlite3

connexion = sqlite3.connect("test.db")
curseur = connexion.cursor()

curseur.execute("""
    CREATE TABLE IF NOT EXISTS films (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titre TEXT,
        genre TEXT
    )
""")
connexion.commit()

curseur.execute("INSERT INTO films (titre, genre) VALUES (?, ?)", ("Alien", "SF"))
curseur.execute("INSERT INTO films (titre, genre) VALUES (?, ?)", ("Titanic", "Drame"))
connexion.commit()

curseur.execute("SELECT * FROM films")
resultats = curseur.fetchall()
print(resultats)

curseur.execute("SELECT * FROM films WHERE genre = ?", ("SF",))
resultats_2 = curseur.fetchall()
print(resultats_2)

curseur.execute("UPDATE films SET genre = ? WHERE genre = ?", ("Romance", "Drame"))
curseur.execute("DELETE FROM films WHERE titre = ?", ("Alien",))

curseur.execute("SELECT * FROM films")
resultats_3 = curseur.fetchall()
print(resultats_3)
