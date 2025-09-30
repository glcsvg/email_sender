from langchain_community.tools.sql_database.tool import QuerySQLDatabaseTool
from langchain_community.utilities import SQLDatabase

def get_db_tool():
    db = SQLDatabase.from_uri("postgresql+psycopg2://user:password@localhost:5432/mydb")
    return QuerySQLDatabaseTool(db=db)
