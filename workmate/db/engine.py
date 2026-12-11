from sqlalchemy import URL, create_engine

from workmate.config import Settings

settings = Settings()

url = URL.create(
    drivername="postgresql+psycopg",
    username=settings.POSTGRES_USER,
    password=settings.POSTGRES_PASSWORD.get_secret_value(),
    host=settings.POSTGRES_HOST,
    port=settings.POSTGRES_PORT,
    database=settings.POSTGRES_DB,
)

engine = create_engine(
    url, pool_size=5, max_overflow=5, pool_timeout=10, pool_pre_ping=True, echo=False
)
