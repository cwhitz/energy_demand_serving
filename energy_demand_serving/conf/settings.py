from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    project_name: str = "energy_demand_serving"
    debug: bool = False
