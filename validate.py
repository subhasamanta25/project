from pydantic import BaseModel


class App(BaseModel):
    name: str
    version: float
    replicas: int


class DB(BaseModel):
    host: str
    port: int


class Config(BaseModel):
    app: App
    database: DB


data = {
    "app": {"name": "my-app", "version": 1.0, "replicas": 3},
    "database": {"host": "localhost", "port": 5432},
}

config = Config(**data)

print(config)
print("App Name:", config.app.name)
print("Database Port:", config.database.port)
print("Database Host:", config.database.host)
print("Database Replicas:", config.app.replicas)
print("Database Version:", config.app.version)
