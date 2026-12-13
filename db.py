import sqlite3
from pathlib import Path

import click
from flask import current_app, g
from flask.cli import with_appcontext


# Conectar ao banco de dados
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row # Para forçar o sqlite a retornar dicionários
    return g.db


# fechar o banco de dados
def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


# Executar as DDL
@click.command("init-db")
@with_appcontext
def init_db_command():
    # lê o conteúdo do schema.sql
    schema = Path(__file__).with_name("schema.sql").read_text() 

    # Conecta no db
    db = get_db()

    #Executa o conteúdo do schema.sql
    db.executescript(schema)
    db.commit()

def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command) # adicionar um comando para que seja possivel iniciar o banco de dados pelo CLI


